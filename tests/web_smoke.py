#!/usr/bin/env python3
"""Webアプリ・LPのスモークテスト（実ブラウザ）。PC と スマートフォン幅で主要機能を確認する。"""
import json, os, subprocess, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parents[1]
CHROME = os.environ.get("AIW_CHROME", "/usr/bin/google-chrome")
results, errors = [], []
SITE = ROOT / "dist" / "site"
# 公開用サイト（preview）を毎回組み立ててから検査する（CI でも単独で動くように）
site_rc = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_site.py")], capture_output=True, text=True).returncode

def check(name, cond):
    results.append((name, bool(cond)))
    if not cond: errors.append(name)

with sync_playwright() as p:
    br = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
    for lang, word in (("ja", "銀行"), ("en", "bank")):
        for vw, vh, tag in ((1280, 900, "pc"), (390, 844, "mobile")):
            ctx = br.new_context(viewport={"width": vw, "height": vh})
            pg = ctx.new_page(); js_err = []
            pg.on("pageerror", lambda e: js_err.append(str(e)))
            base = (ROOT / "web-app" / lang / "index.html").as_uri()
            pg.goto(base + "#/"); pg.wait_for_selector("main")
            check(f"{lang}/{tag} home renders", pg.locator(".card").count() >= 6)
            check(f"{lang}/{tag} no horizontal overflow", pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            pg.goto(base + "#/prompts?q=" + word); pg.wait_for_timeout(200)
            check(f"{lang}/{tag} search finds bank prompt", "ACC-005" in pg.inner_text("main"))
            pg.goto(base + "#/prompts?level=2"); pg.wait_for_timeout(200)
            check(f"{lang}/{tag} difficulty filter", pg.locator(".card").count() >= 1 and "ACC-001" not in pg.inner_text("main"))
            pg.goto(base + "#/p/ACC-008"); pg.wait_for_selector("#pf")
            pg.fill("#f_to", "TEST-RECIPIENT"); pg.fill("#f_facts", "TEST-FACTS-121000")
            pg.click("#pf button[type=submit]"); pg.wait_for_timeout(100)
            built = pg.inner_text("#builtText")
            check(f"{lang}/{tag} form builds prompt", "TEST-RECIPIENT" in built and "TEST-FACTS-121000" in built and "{{" not in built)
            pg.click("#copyBuilt"); pg.click("#fav")
            pg.goto(base + "#/favorites"); pg.wait_for_timeout(100)
            check(f"{lang}/{tag} favorite saved", "ACC-008" in pg.inner_text("main"))
            pg.goto(base + "#/lesson/1"); pg.wait_for_selector("#quiz")
            check(f"{lang}/{tag} lesson video present", pg.locator("video source").count() >= 1)
            pg.check("input[name=q0][value='1']"); pg.click("#quiz button[type=submit]")
            check(f"{lang}/{tag} quiz feedback", "✓" in pg.inner_text("#r0"))
            pg.click("#done"); pg.goto(base + "#/course"); pg.wait_for_timeout(100)
            check(f"{lang}/{tag} progress tracked", pg.locator("li.done").count() >= 1)
            pg.goto(base + "#/lesson/3"); pg.wait_for_timeout(100)
            check(f"{lang}/{tag} paid lesson locked", pg.locator(".notice").count() >= 1 and pg.locator("#quiz").count() == 0)
            pg.goto(base + "#/samples"); pg.wait_for_timeout(100)
            check(f"{lang}/{tag} sample files listed", pg.locator("main a[download]").count() >= 8)
            ev = pg.evaluate("JSON.parse(localStorage.getItem('aiw:events')||'[]').map(e=>e.ev)")
            check(f"{lang}/{tag} analytics events", {"copy", "build_prompt", "view_lesson", "quiz"} <= set(ev))
            check(f"{lang}/{tag} no JS errors", not js_err)
            lp = (ROOT / "landing-page" / lang / "index.html").as_uri()
            pg.goto(lp); pg.wait_for_timeout(100)
            check(f"{lang}/{tag} LP no overflow", pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            check(f"{lang}/{tag} LP buy disabled", pg.locator("[aria-disabled=true]").count() >= 3)
            ctx.close()
    # ---- 公開用サイト dist/site（T-010：GitHub Pages 公開準備。公開はしない） ----
    check("site build + link check ok", site_rc == 0)
    rd = json.loads((ROOT / "quality-control" / "site_readiness.json").read_text(encoding="utf-8"))
    check("site preview mode", rd["mode"] == "preview")
    check("site has .nojekyll/404/robots", all((SITE / f).exists() for f in (".nojekyll", "404.html", "robots.txt")))
    check("site robots disallow all (preview)", "Disallow: /" in (SITE / "robots.txt").read_text())
    check("site admin.html excluded", not (SITE / "web-app" / "admin.html").exists())
    check("site paid lesson files excluded", not list(SITE.glob("products/accounting/*/day*")))
    check("site free PDFs present", len(list(SITE.glob("products/accounting/*/free/*.pdf"))) >= 2)
    paid_text = {}
    for lang in ("ja", "en"):
        d = json.loads((SITE / "web-app" / "assets" / "data" / f"{lang}.js").read_text(encoding="utf-8")[len("window.AIW="):].rstrip().rstrip(";"))
        paid = [l for l in d["lessons"] if l["access"] != "free"]
        check(f"site {lang} paid lessons stubbed", paid and all(l.get("_stub") and "steps" not in l and "quiz" not in l for l in paid))
        check(f"site {lang} paid explainer videos excluded", not any(f"explainer-d{l['day']:02d}" in d["video_files"] for l in paid))
        paid_text[lang] = [l["day"] for l in paid]
        pp = [x for x in d["prompts"] if not x.get("free")]
        check(f"site {lang} paid prompts stubbed", all(x.get("_stub") and "template" not in x and "form_fields" not in x for x in pp))
    ctx = br.new_context(viewport={"width": 390, "height": 844})
    pg = ctx.new_page(); js_err = []
    pg.on("pageerror", lambda e: js_err.append(str(e)))
    html_all = list(SITE.rglob("*.html"))
    check("site all pages noindex (preview)", all('name="robots"' in h.read_text(encoding="utf-8") for h in html_all))
    for lang in ("ja", "en"):
        pg.goto((SITE / "landing-page" / lang / "index.html").as_uri()); pg.wait_for_timeout(100)
        app_link = pg.locator(f'a[href*="web-app/{lang}/"]').first
        check(f"site {lang} LP links to app", app_link.count() == 1)
        app_link.click(); pg.wait_for_selector("main .card")
        check(f"site {lang} app opens from LP", pg.locator(".card").count() >= 6)
        pg.evaluate("localStorage.setItem('aiw:unlock','true')")  # 端末側の解除フラグがあっても本文は出ない
        pg.goto(pg.url.split("#")[0] + f"#/lesson/{paid_text[lang][0]}"); pg.wait_for_timeout(150)
        check(f"site {lang} paid lesson locked even if unlocked flag", pg.locator(".notice").count() >= 1 and pg.locator("#quiz").count() == 0)
        pg.goto(pg.url.split("#")[0] + "#/lesson/1"); pg.wait_for_selector("#quiz")
        check(f"site {lang} free lesson + video works", pg.locator("video source").count() >= 1)
        pg.evaluate("localStorage.removeItem('aiw:unlock')")
    pg.goto((SITE / "index.html").as_uri()); pg.wait_for_url("**/landing-page/*/index.html", timeout=5000)
    check("site root redirects to LP", "/landing-page/" in pg.url)
    pg.goto((SITE / "404.html").as_uri())
    check("site 404 links home", pg.locator('a[href="index.html"]').count() == 1)
    check("site no JS errors", not js_err)
    ctx.close()
    br.close()
out = ROOT / "quality-control" / "web_smoke.json"
out.write_text(json.dumps({"results": results, "failed": errors}, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{sum(r[1] for r in results)}/{len(results)} passed"); [print("FAIL", e) for e in errors]
sys.exit(1 if errors else 0)
