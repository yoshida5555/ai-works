#!/usr/bin/env python3
"""GitHub Pages 等の静的ホスティング用に、公開用サイト一式を dist/site/ に組み立てる（T-010）。

これは「公開準備」だけを行う。デプロイ（公開）はしない。公開は APPROVALS.json の A-007 承認後。

出力（dist/ は .gitignore 対象）:
  dist/site/index.html                       言語自動判定 → landing-page/<lang>/
  dist/site/landing-page/<lang>/*.html       販売LP・法務ページ
  dist/site/web-app/<lang>/ assets/ media/ sample-data/   Webアプリ（admin.html は含めない）
  dist/site/products/accounting/<lang>/free/*.pdf          無料配布PDFのみ（有料教材は含めない）
  dist/site/404.html  .nojekyll  robots.txt  (public のみ sitemap.xml)
  quality-control/site_readiness.json / .md  公開前チェックの結果

有料教材の保護：公開用 assets/data/<lang>.js では有料 Day の本文（手順・プロンプト・クイズ等）を削除し、
目次表示に必要な項目だけを残す（_stub=true）。有料 Day の解説動画も同梱しない。

使い方:
  python3 scripts/build_site.py                 # preview（noindex・robots 全拒否）。いつでも実行してよい
  python3 scripts/build_site.py --mode public --base-url https://example.github.io/ai-works/
                                                # A-007 が approved でないと拒否する
"""
import argparse
import html.parser
import json
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist" / "site"
QC = ROOT / "quality-control"
FILE_WARN_MB = 50      # GitHub の推奨上限（100MB でpush拒否）
SITE_LIMIT_MB = 1000   # GitHub Pages の公開サイト上限 1GB
# 有料 Day でも目次・ロック画面に必要な項目
PROMPT_STUB_KEYS = ("id", "title", "job", "task", "category", "difficulty", "purpose", "inputs", "ai", "plan", "free", "day",
                    "last_verified", "verification_status", "version", "region_dependency", "sale_ready")
STUB_KEYS = ("id", "day", "version", "updated", "access", "title", "problem", "before", "after", "deliverable",
             "minutes", "tools", "plan", "main_prompt", "related_prompts", "expert_review", "sample_data")  # sample_data はファイル名だけ（サンプル画面の「使う教材」に使う）。related_prompts はIDだけ（T-036 プロンプト画面の「使う教材」に使う）
NOINDEX = '<meta name="robots" content="noindex,nofollow">'


def load_js_data(p):
    s = p.read_text(encoding="utf-8")
    pre = "window.AIW="
    assert s.startswith(pre), p
    return json.loads(s[len(pre):].rstrip().rstrip(";"))


def langs_built():
    return sorted(p.stem for p in (ROOT / "web-app" / "assets" / "data").glob("*.js"))


def approval_status(aid):
    a = json.loads((ROOT / "APPROVALS.json").read_text(encoding="utf-8"))
    for it in a["items"]:
        if it["id"] == aid:
            return it.get("status")
    return None


class Links(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ("href", "src", "poster") and v:
                self.refs.append(v)


def check_links(site):
    """サイト内の相対リンクがすべてサイト内の実在ファイルを指すか確認する。"""
    broken, outside = [], []
    for h in site.rglob("*.html"):
        p = Links()
        p.feed(h.read_text(encoding="utf-8"))
        for r in p.refs:
            u = urlsplit(r)
            if u.scheme or r.startswith(("#", "//", "mailto:", "tel:", "javascript:")) or not u.path:
                continue
            t = (h.parent / unquote(u.path)).resolve()
            if site.resolve() not in t.parents and t != site.resolve():
                outside.append(f"{h.relative_to(site)} -> {r}")
                continue
            if t.is_dir():
                t = t / "index.html"
            if not t.exists():
                broken.append(f"{h.relative_to(site)} -> {r}")
    # app.js 内の固定リンク（LPへの戻り先）
    js = site / "web-app" / "assets" / "app.js"
    for m in re.findall(r'href="(\.\./\.\./[^"$]+)\$\{LANG\}([^"]*)"', js.read_text(encoding="utf-8")):
        for lang in langs_built():
            t = (site / "web-app" / lang / (m[0] + lang + m[1])).resolve()
            if not t.exists():
                broken.append(f"web-app/assets/app.js -> {m[0]}{lang}{m[1]}")
    return broken, outside


def strip_paid(site, lang, report):
    p = site / "web-app" / "assets" / "data" / f"{lang}.js"
    d = load_js_data(p)
    drop_videos = set()
    stubs = []
    for i, l in enumerate(d["lessons"]):
        if l.get("access") == "free":
            continue
        drop_videos.add(l.get("videos", {}).get("explainer"))
        d["lessons"][i] = {k: l[k] for k in STUB_KEYS if k in l} | {"_stub": True}
        stubs.append(l["day"])
    for vid in list(d["video_files"]):
        if vid in drop_videos:
            for k in ("src", "poster", "vtt"):
                f = d["video_files"][vid].get(k)
                if f:
                    (site / "web-app" / lang / f).resolve().unlink(missing_ok=True)
            del d["video_files"][vid]
    p.write_text("window.AIW=" + json.dumps(d, ensure_ascii=False) + ";\n", encoding="utf-8")
    report["paid_lessons_stubbed"][lang] = stubs
    report["paid_videos_excluded"][lang] = sorted(v for v in drop_videos if v)
    # D-2026-12-09-01: 有料プロンプトは公開用データから本文（テンプレ・入力欄・例・検証項目）を除き、目次情報だけ残す
    stubbed_prompts = []
    for i, x in enumerate(d["prompts"]):
        if not x.get("free"):
            d["prompts"][i] = {k: x[k] for k in PROMPT_STUB_KEYS if k in x} | {"_stub": True}
            stubbed_prompts.append(x["id"])
    p.write_text("window.AIW=" + json.dumps(d, ensure_ascii=False) + ";\n", encoding="utf-8")
    report["paid_prompts_stubbed"][lang] = sorted(stubbed_prompts)
    report["paid_prompts_visible"][lang] = sorted(x["id"] for x in d["prompts"] if not x.get("free") and not x.get("_stub"))


def add_noindex(site):
    for h in site.rglob("*.html"):
        s = h.read_text(encoding="utf-8")
        if 'name="robots"' not in s:
            s = s.replace("<head>", "<head>" + NOINDEX, 1)
            h.write_text(s, encoding="utf-8")


def build(mode="preview", base_url=""):
    if mode == "public":
        if approval_status("A-007") != "approved":
            sys.exit("拒否：A-007（Webアプリ・LPの公開）が approved ではないため public ビルドはできません。preview を使ってください。")
        if not base_url.startswith("https://"):
            sys.exit("public には --base-url https://... が必要です。")
    langs = langs_built()
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    report = {"mode": mode, "langs": langs, "paid_lessons_stubbed": {}, "paid_videos_excluded": {}, "paid_prompts_visible": {}, "paid_prompts_stubbed": {}}

    shutil.copytree(ROOT / "web-app", DIST / "web-app", ignore=shutil.ignore_patterns("admin.html", "*.tmp*"))
    shutil.copytree(ROOT / "landing-page", DIST / "landing-page")
    for lang in langs:
        src = ROOT / "products" / "accounting" / lang / "free"
        dst = DIST / "products" / "accounting" / lang / "free"
        dst.mkdir(parents=True)
        for pdf in src.glob("*.pdf"):
            shutil.copy2(pdf, dst / pdf.name)
        strip_paid(DIST, lang, report)

    # ルート：言語判定して LP へ
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="landing-page/{l}/index.html">' for l in langs)
    (DIST / "index.html").write_text(
        f'<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>AI WORKS</title>{alt}'
        '<script>(function(){var s=' + json.dumps(langs) + ';var l=(localStorage.getItem("aiw:lang")||navigator.language||"en").toLowerCase();'
        'var m=s.find(function(x){return l.indexOf(x.toLowerCase())===0;})||"en";location.replace("landing-page/"+m+"/index.html");})();</script></head>'
        '<body>' + " ".join(f'<a href="landing-page/{l}/index.html">{l}</a>' for l in langs) + '</body></html>', encoding="utf-8")
    # 404（GitHub Pages はサイト直下の 404.html を使う。どの階層からでも動くよう絶対パスを使わない）
    (DIST / "404.html").write_text(
        '<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>404 | AI WORKS</title>'
        '<style>body{font-family:system-ui,sans-serif;max-width:640px;margin:4rem auto;padding:0 1rem;line-height:1.7}</style></head><body>'
        '<h1>404</h1><p>ページが見つかりません。 / Page not found.</p>'
        '<p><a id="home" href="index.html">AI WORKS トップへ / Go to top</a></p>'
        '</body></html>', encoding="utf-8")
    (DIST / ".nojekyll").write_text("", encoding="utf-8")
    if mode == "preview":
        add_noindex(DIST)
        (DIST / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    else:
        base = base_url.rstrip("/") + "/"
        pages = [p.relative_to(DIST).as_posix() for p in sorted(DIST.rglob("*.html")) if p.name != "404.html"]
        (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
                                          "".join(f"  <url><loc>{base}{p}</loc></url>\n" for p in pages) + "</urlset>\n", encoding="utf-8")
        (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}sitemap.xml\n", encoding="utf-8")

    # 検査
    files = [p for p in DIST.rglob("*") if p.is_file()]
    size = sum(p.stat().st_size for p in files)
    big = sorted(((p.stat().st_size, p.relative_to(DIST).as_posix()) for p in files), reverse=True)[:3]
    broken, outside = check_links(DIST)
    leaked = [p.relative_to(DIST).as_posix() for p in files
              if p.name == "admin.html" or re.search(r"products/accounting/[^/]+/day\d+", p.as_posix()) or p.suffix in (".env", ".key")]
    report |= {"files": len(files), "size_mb": round(size / 1e6, 1), "largest": [{"path": n, "mb": round(s / 1e6, 1)} for s, n in big],
               "broken_links": broken, "links_outside_site": outside, "leaked_private_files": leaked,
               "size_ok": size / 1e6 < SITE_LIMIT_MB and all(s / 1e6 < FILE_WARN_MB for s, _ in big)}
    report["blocking_approvals"] = [aid for aid in ("A-002", "A-005", "A-006", "A-007") if approval_status(aid) != "approved"]
    report["ok"] = not broken and not outside and not leaked and report["size_ok"]
    QC.mkdir(exist_ok=True)
    (QC / "site_readiness.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    md = [f"# 公開準備チェック（{mode}）", "", "自動生成：`python3 scripts/build_site.py`。このファイルは公開を意味しません。", "",
          f"- 技術チェック：{'合格' if report['ok'] else '不合格'}（壊れたリンク {len(broken)} / サイト外リンク {len(outside)} / 非公開ファイル混入 {len(leaked)}）",
          f"- 容量：{report['size_mb']} MB・{len(files)} ファイル（上限 1GB／1ファイル {FILE_WARN_MB}MB 目安）",
          f"- 有料 Day の本文を除外：{report['paid_lessons_stubbed']}",
          f"- 有料 Day の解説動画を除外：{report['paid_videos_excluded']}",
          f"- 有料プロンプトの本文を除外（D-2026-12-09-01）：{report['paid_prompts_stubbed']}／本文が残っている有料プロンプト：{report['paid_prompts_visible']}",
          f"- 公開前に必要な承認（未承認）：{', '.join(report['blocking_approvals']) or 'なし'}", ""]
    md += [f"- 壊れたリンク：{b}" for b in broken] + [f"- サイト外リンク：{b}" for b in outside] + [f"- 混入：{b}" for b in leaked]
    (QC / "site_readiness.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["preview", "public"], default="preview")
    ap.add_argument("--base-url", default="")
    a = ap.parse_args()
    r = build(a.mode, a.base_url)
    print(json.dumps({k: r[k] for k in ("mode", "ok", "files", "size_mb", "broken_links", "links_outside_site", "leaked_private_files", "blocking_approvals")}, ensure_ascii=False))
    sys.exit(0 if r["ok"] else 1)


if __name__ == "__main__":
    main()
