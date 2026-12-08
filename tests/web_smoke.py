#!/usr/bin/env python3
"""Webアプリ・LPのスモークテスト（実ブラウザ）。PC と スマートフォン幅で主要機能を確認する。"""
import json, os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parents[1]
CHROME = os.environ.get("AIW_CHROME", "/usr/bin/google-chrome")
results, errors = [], []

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
    br.close()
out = ROOT / "quality-control" / "web_smoke.json"
out.write_text(json.dumps({"results": results, "failed": errors}, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{sum(r[1] for r in results)}/{len(results)} passed"); [print("FAIL", e) for e in errors]
sys.exit(1 if errors else 0)
