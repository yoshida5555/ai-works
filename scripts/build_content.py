#!/usr/bin/env python3
"""マスターデータから全言語の成果物を生成する（AI不使用の定型処理）。

生成物:
  prompts/<lang>/library.json, PROMPTS.md       プロンプトライブラリ
  curriculum/<lang>/curriculum.md                カリキュラム
  products/accounting/<lang>/dayNN.{md,html,pdf} Web教材・PDF教材
  products/accounting/<lang>/free/*.pdf          無料配布PDF
  web-app/<lang>/index.html, assets/data/*.js    Webアプリ（言語別URL・hreflang）
  landing-page/<lang>/*.html                     販売LP・法務ページ
使い方: python3 scripts/build_content.py [--lang ja,en] [--no-pdf]
"""
import argparse
import html
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aiw import content as C  # noqa: E402

ROOT = C.ROOT
CHROME = shutil.which("google-chrome") or shutil.which("chromium")
E = html.escape

L10N = {
    "ja": {"day": "Day", "problem": "解決する業務課題", "before": "使う前", "after": "使った後", "deliverable": "完成する成果物",
           "tools": "必要なAIツール", "plan": "必要な契約プラン", "glossary": "用語の説明", "points": "ポイント", "steps": "初心者向け操作手順", "send_how": "貼り付けて送信のくわしい操作（共通手順）",
           "prompt": "コピペ用完成プロンプト", "sample": "練習用サンプルデータ", "output": "想定される出力例", "check": "出力の検証チェックリスト",
           "mistakes": "よくある失敗と修正方法", "advanced": "応用プロンプト", "videos": "動画", "quiz": "理解度確認テスト", "answers": "解答",
           "minutes": "所要時間", "min": "分", "version": "版", "review": "専門家レビュー", "pending": "レビュー待ち（公開前に有資格者の確認が必要）", "not_required": "対象外（会計・税務・監査の判断を含まない）",
           "privacy": "入力してはいけない情報", "sources": "出典", "explainer": "解説動画", "short": "ショート動画", "free": "無料", "paid": "有料",
           "lib_title": "実務プロンプトライブラリ", "free_title": "経理のためのAI実務プロンプト10選", "free_sub": "＋AI初心者チェックリスト＋28日間ロードマップ",
           "checklist_title": "AI初心者チェックリスト（使う前に毎回確認）", "roadmap": "28日間ロードマップ", "fictional": "教材内の会社名・データはすべて架空です。",
           "id": "ID", "job": "対象職種", "task": "対象業務", "difficulty": "難易度", "purpose": "利用目的", "inputs": "必要な入力情報", "ai": "対応AI",
           "verify": "検証方法", "cautions": "注意事項", "verified": "最終検証日", "status": "検証状況", "input_ex": "入力例", "form": "フォーム項目（レベル2）",
           "fill_in": "【ここに入力】に入れる内容（プロンプトの上から順）", "theme": "テーマ",
           "check_scope": "動作確認の範囲：制作環境の Claude で確認し、出力例の数値は元データと照合しています。ChatGPT・Claude・Gemini の一般向けアプリでの確認はまだ行っていません。"},
    "en": {"day": "Day", "problem": "The problem this solves", "before": "Before", "after": "After", "deliverable": "What you'll make",
           "tools": "AI tools needed", "plan": "Plan needed", "glossary": "Key terms", "points": "Key points", "steps": "Step-by-step for beginners", "send_how": "How to paste and send (common steps)",
           "prompt": "Ready-to-paste prompt", "sample": "Practice data", "output": "Example output", "check": "Output checklist",
           "mistakes": "Common mistakes and fixes", "advanced": "Advanced prompts", "videos": "Videos", "quiz": "Quick quiz", "answers": "Answers",
           "minutes": "Time", "min": "min", "version": "Version", "review": "Expert review", "pending": "Pending (must be checked by a qualified reviewer before release)", "not_required": "Not required (no accounting, tax or audit judgments)",
           "privacy": "Never enter", "sources": "Sources", "explainer": "Explainer video", "short": "Short video", "free": "Free", "paid": "Paid",
           "lib_title": "Practical Prompt Library", "free_title": "10 Practical AI Prompts for Accounting", "free_sub": "+ AI beginner checklist + 28-day roadmap",
           "checklist_title": "AI beginner checklist (check every time)", "roadmap": "28-day roadmap", "fictional": "All company names and data are fictional.",
           "id": "ID", "job": "Roles", "task": "Task", "difficulty": "Level", "purpose": "Purpose", "inputs": "What you need", "ai": "Works with",
           "verify": "How to check", "cautions": "Cautions", "verified": "Last checked", "status": "Check status", "input_ex": "Example input", "form": "Form fields (Level 2)",
           "fill_in": "What goes in each [PASTE HERE] (top to bottom)", "theme": "Topic",
           "check_scope": "What we checked: prompts were run with Claude in our production environment, and numbers in the examples were matched to the source data. They have not yet been tested in the ChatGPT, Claude or Gemini consumer apps."},
}
DIFF = {"ja": ["", "かんたん", "ふつう", "応用"], "en": ["", "Easy", "Medium", "Advanced"]}
BEGINNER_CHECK = {
    "ja": ["実在の取引先名・個人名・口座番号・未公表の業績を入力していない", "会社のAI利用ルールを確認した", "新しいチャットで始めた",
           "AIの答えの数字を、元データやExcelで再計算した", "AIが書いた『原因』や『事実』に根拠があるか確認した",
           "会計処理・税務・支払・承認の最終判断は自分（または専門家）が行った", "答えがおかしいときは、新しいチャットでやり直した"],
    "en": ["I did not enter real customer names, personal names, bank details or unpublished results", "I checked my company's AI policy", "I started a new chat",
           "I recalculated the AI's numbers against the source or in Excel", "I checked that every 'cause' or 'fact' the AI wrote has evidence",
           "Final accounting, tax, payment and approval decisions were made by me (or a professional)", "When the answer looked wrong, I started over in a new chat"],
}



def review_label(l, t):
    """専門家レビューの表示。required=false の教材は『対象外』と明示する（レビュー待ちと誤表示しない）。"""
    er = l["expert_review"]
    if er["status"] == "approved":
        return "approved"
    return t["not_required"] if er.get("required") is False else t["pending"]


def vref(lang, vid, md=True):
    """動画の参照。まだ生成されていない動画は「未制作」と明示する（存在しないファイルを案内しない）。"""
    if (ROOT / "video-factory" / "renders" / lang / f"{vid}.mp4").exists():
        return f"`video-factory/renders/{lang}/{vid}.mp4`" if md else vid
    return f"{vid}（未制作）" if lang == "ja" else f"{vid} (not yet produced)"

def level1(p, lang):
    ph = "【ここに入力】" if lang == "ja" else "[PASTE HERE]"
    import re
    return re.sub(r"\{\{(\w+)\}\}", ph, p["template"])


def fill_in_labels(p):
    """プロンプト内の入力欄を、出てくる順に並べたラベル一覧。PDF では入力欄の表示がすべて同じため、何を入れるかを別に示す。"""
    import re
    labels = {f["key"]: f["label"] for f in p["form_fields"]}
    return [labels[k] for k in re.findall(r"\{\{(\w+)\}\}", p["template"])]


def md_table_to_html(text):
    out, tbl = [], []

    def flush():
        if not tbl:
            return
        rows = [r.strip().strip("|").split("|") for r in tbl if not r.strip().startswith("|-") and not r.strip().startswith("| -") and set(r.strip()) - set("|-: ")]
        out.append("<table>" + "".join("<tr>" + "".join(("<th>" if i == 0 else "<td>") + E(c.strip()) + ("</th>" if i == 0 else "</td>") for c in r) + "</tr>" for i, r in enumerate(rows)) + "</table>")
        tbl.clear()
    for line in text.split("\n"):
        if line.strip().startswith("|"):
            tbl.append(line)
            continue
        flush()
        out.append("<br>" if not line.strip() else f"<div>{E(line)}</div>")
    flush()
    return "".join(out)


def ordered_steps(st, l):
    """操作手順を実際に行う順に並べる。[(手順, くわしい操作のリスト)]。
    共通手順「貼り付けて送信」は、教材の中で AI に送る手順（send=true）の内側に入れる。"""
    return [(s, []) for s in st["open_ai"]] + [(s, st["paste_and_send"] if s.get("send") else []) for s in l["steps"]]


# ---------------- Markdown 生成 ----------------
def lesson_md(b, l):
    t = L10N[b["lang"]]
    lang = b["lang"]
    st = b["common_steps"]
    mp = next((p for p in b["prompts"] if p["id"] == l["main_prompt"]), None)
    o = [f"# {t['day']} {l['day']}｜{l['title']}", "",
         f"- {t['version']}: {l['version']}（{l['updated']}） / {t['minutes']}: {l['minutes']}{t['min']} / {t['free'] if l['access']=='free' else t['paid']}",
         f"- {t['review']}: {review_label(l, t)}", "",
         f"## 1. {t['problem']}", l["problem"], "", f"## 2. {t['before']} / {t['after']}", f"- **{t['before']}**: {l['before']}", f"- **{t['after']}**: {l['after']}", "",
         f"## 3. {t['deliverable']}", l["deliverable"], "", f"## 4. {t['tools']}", " / ".join(l["tools"]), "", f"## 5. {t['plan']}", l["plan"], "",
         f"## {t['glossary']}"] + [f"- **{g['term']}**: {g['plain']}" for g in l["glossary"]] + ["", f"## {t['points']}"] + [f"- {k}" for k in l["key_points"]]
    o += ["", f"## 6. {t['steps']}"]
    for i, (s, subs) in enumerate(ordered_steps(st, l), 1):
        o.append(f"{i}. **{s['action']}** — {s['detail']}")
        if subs:
            o += [f"    - {t['send_how']}"] + [f"        {j}. **{x['action']}** — {x['detail']}" for j, x in enumerate(subs, 1)]
    o += ["", f"> {st['ui_note']}", f"> **{t['privacy']}**: {st['privacy']}", ""]
    if mp:
        o += [f"## 7. {t['prompt']}（{mp['id']}）", "```text", level1(mp, lang), "```", ""]
    o += [f"## 8. {t['sample']}"] + [f"- `sample-data/{lang}/{f}`" for f in l["sample_data"]] + [""]
    if mp:
        o += [f"## 9. {t['output']}", mp["output_example"], ""]
    o += [f"## 10. {t['check']}"] + [f"- [ ] {c}" for c in l["checklist"]]
    o += ["", f"## 11. {t['mistakes']}"] + [f"- **{m['problem']}** → {m['fix']}" for m in l["mistakes"] + st["recover"]]
    o += ["", f"## 12. {t['advanced']}"]
    for a in l["advanced_prompts"]:
        o += [f"### {a['title']}", "```text", a["prompt"], "```"]
    o += ["", f"## 13. {t['videos']}", f"- {t['explainer']}: {vref(lang, l['videos']['explainer'])}",
          f"- {t['short']}: {vref(lang, l['videos']['short'])}", "", f"## 14. {t['quiz']}"]
    for i, q in enumerate(l["quiz"], 1):
        o += [f"{i}. {q['q']}"] + [f"   - ({chr(97+j)}) {c}" for j, c in enumerate(q["choices"])]
    o += ["", f"<details><summary>{t['answers']}</summary>", ""] + [f"{i}. ({chr(97+q['answer'])}) {q['explain']}" for i, q in enumerate(l["quiz"], 1)] + ["", "</details>", ""]
    if l.get("sources"):
        o += [f"## {t['sources']}"] + [f"- [{s['title']}]({s['url']})（{s['checked']}）" for s in l["sources"]]
    o += ["", f"*{t['fictional']}*", ""]
    return "\n".join(o)


def prompt_md(p, lang):
    t = L10N[lang]
    o = [f"## {p['id']} {p['title']}", "", f"| {t['id']} | {p['id']} |", "|---|---|",
         f"| {t['job']} | {' / '.join(p['job'])} |", f"| {t['task']} | {p['task']} |", f"| {t['difficulty']} | {DIFF[lang][p['difficulty']]} |",
         f"| {t['purpose']} | {p['purpose']} |", f"| {t['inputs']} | {' / '.join(p['inputs'])} |", f"| {t['ai']} | {' / '.join(p['ai'])} |",
         f"| {t['plan']} | {p['plan']} |", f"| {t['verified']} | {p['last_verified']} |", f"| {t['version']} | {p['version']} |",
         f"| {t['status']} | {p['verification_status']} |", "", "```text", level1(p, lang), "```", "",
         f"**{t['form']}**: " + ", ".join(f"`{f['key']}`={f['label']}" for f in p["form_fields"]), "",
         f"**{t['input_ex']}**", "```json", json.dumps(p["input_example"], ensure_ascii=False, indent=1), "```", "",
         f"**{t['output']}**", "", p["output_example"], "", f"**{t['verify']}**"] + [f"- {v}" for v in p["verification"]]
    o += ["", f"**{t['cautions']}**"] + [f"- {v}" for v in p["cautions"]] + ["", "---", ""]
    return "\n".join(o)


# ---------------- HTML（Web教材・PDF） ----------------
PRINT_CSS = """
@page{size:A4;margin:16mm 14mm}
body{font-family:"IPAGothic","DejaVu Sans",sans-serif;color:#1F2933;line-height:1.65;font-size:10.5pt}
h1{color:#1B2A4A;font-size:18pt;border-bottom:3px solid #0F9F8F;padding-bottom:4pt}
h2{color:#1B2A4A;font-size:12.5pt;border-left:4pt solid #0F9F8F;padding-left:6pt;margin-top:16pt;page-break-after:avoid}
h3{font-size:11pt}
pre{white-space:pre-wrap;word-break:break-word;background:#F3F5F8;border:1px solid #CBD2D9;border-radius:4pt;padding:8pt;font-size:9.5pt;page-break-inside:avoid}
table{border-collapse:collapse;width:100%;font-size:9pt;margin:4pt 0;page-break-inside:auto}th,td{border:1px solid #CBD2D9;padding:3pt 5pt;text-align:left;vertical-align:top}th{background:#EEF2F6}
.meta{color:#5B6776;font-size:9pt}.box{border:1px solid #F2A33A;background:#FFF8E6;padding:6pt 8pt;border-radius:4pt}
.ba{display:flex;gap:8pt}.ba div{flex:1;border:1px solid #CBD2D9;border-radius:4pt;padding:6pt}
.cover{height:240mm;display:flex;flex-direction:column;justify-content:center;background:#1B2A4A;color:#fff;padding:20mm;margin:-16mm -14mm 0 -14mm;page-break-after:always}
.cover h1{color:#fff;border:0;font-size:26pt}.cover p{font-size:12pt}
.sub{border-left:3pt solid #CBD2D9;background:#F7F9FB;padding:4pt 8pt;margin:4pt 0;font-size:9.5pt}.sub ol{margin:2pt 0}
.ck li{list-style:none}.ck li:before{content:"☐ ";}
html:not([lang=ja]) body{font-family:"DejaVu Sans","Liberation Sans",sans-serif}
"""


def page(title, body, lang, extra_head=""):
    d = C.locales()["locales"][lang].get("dir", "ltr")
    return f"<!DOCTYPE html><html lang=\"{lang}\" dir=\"{d}\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><title>{E(title)}</title><style>{PRINT_CSS}</style>{extra_head}</head><body>{body}</body></html>"


def send_html(subs, t):
    if not subs:
        return ""
    return f"<div class='sub'><b>{t['send_how']}</b><ol type='a'>" + "".join(f"<li><b>{E(x['action'])}</b><br>{E(x['detail'])}</li>" for x in subs) + "</ol></div>"


def lesson_html(b, l):
    t = L10N[b["lang"]]
    lang = b["lang"]
    st = b["common_steps"]
    mp = next((p for p in b["prompts"] if p["id"] == l["main_prompt"]), None)
    h = [f"<h1>{t['day']} {l['day']}｜{E(l['title'])}</h1>",
         f"<p class='meta'>{t['version']} {E(l['version'])}（{l['updated']}） ・ {t['minutes']} {l['minutes']}{t['min']} ・ {t['review']}: {E(review_label(l, t))}</p>",
         f"<h2>1. {t['problem']}</h2><p>{E(l['problem'])}</p>",
         f"<h2>2. {t['before']} / {t['after']}</h2><div class='ba'><div><b>{t['before']}</b><br>{E(l['before'])}</div><div><b>{t['after']}</b><br>{E(l['after'])}</div></div>",
         f"<h2>3. {t['deliverable']}</h2><p>{E(l['deliverable'])}</p><h2>4. {t['tools']}</h2><p>{E(' / '.join(l['tools']))}</p><h2>5. {t['plan']}</h2><p>{E(l['plan'])}</p>",
         f"<h2>{t['glossary']}</h2><ul>" + "".join(f"<li><b>{E(g['term'])}</b>: {E(g['plain'])}</li>" for g in l["glossary"]) + "</ul>",
         f"<h2>{t['points']}</h2><ul>" + "".join(f"<li>{E(k)}</li>" for k in l["key_points"]) + "</ul>",
         f"<h2>6. {t['steps']}</h2><ol>" + "".join(f"<li><b>{E(s['action'])}</b><br>{E(s['detail'])}{send_html(subs, t)}</li>" for s, subs in ordered_steps(st, l)) + "</ol>",
         f"<p class='meta'>{E(st['ui_note'])}</p><p class='box'><b>{t['privacy']}</b>: {E(st['privacy'])}</p>"]
    if mp:
        h.append(f"<h2>7. {t['prompt']}（{mp['id']}）</h2><pre>{E(level1(mp, lang))}</pre>")
    h.append(f"<h2>8. {t['sample']}</h2><ul>" + "".join(f"<li>sample-data/{lang}/{E(f)}</li>" for f in l["sample_data"]) + "</ul>")
    if mp:
        h.append(f"<h2>9. {t['output']}</h2>{md_table_to_html(mp['output_example'])}")
    h.append(f"<h2>10. {t['check']}</h2><ul class='ck'>" + "".join(f"<li>{E(c)}</li>" for c in l["checklist"]) + "</ul>")
    h.append(f"<h2>11. {t['mistakes']}</h2><ul>" + "".join(f"<li><b>{E(m['problem'])}</b> → {E(m['fix'])}</li>" for m in l["mistakes"] + st["recover"]) + "</ul>")
    h.append(f"<h2>12. {t['advanced']}</h2>" + "".join(f"<h3>{E(a['title'])}</h3><pre>{E(a['prompt'])}</pre>" for a in l["advanced_prompts"]))
    h.append(f"<h2>13. {t['videos']}</h2><p>{t['explainer']}: {E(vref(lang, l['videos']['explainer'], md=False))} ／ {t['short']}: {E(vref(lang, l['videos']['short'], md=False))}</p>")
    h.append(f"<h2>14. {t['quiz']}</h2><ol>" + "".join(f"<li>{E(q['q'])}<br>" + " ".join(f"({chr(97+j)}) {E(c)}" for j, c in enumerate(q["choices"])) + "</li>" for q in l["quiz"]) + "</ol>")
    h.append(f"<p class='meta'>{t['answers']}: " + " ／ ".join(f"{i}-({chr(97+q['answer'])})" for i, q in enumerate(l["quiz"], 1)) + "</p>")
    h.append(f"<p class='meta'>{t['fictional']}</p>")
    return page(f"Day {l['day']} {l['title']}", "".join(h), lang)


def free_pdf_html(b):
    lang, t = b["lang"], L10N[b["lang"]]
    cur = b["curriculum"]
    h = [f"<div class='cover'><p>AI WORKS</p><h1>{E(t['free_title'])}</h1><p>{E(t['free_sub'])}</p><p style='font-size:10pt;opacity:.8'>{E(cur['audience'])}<br>{E(t['fictional'])}</p></div>"]
    h.append(f"<h2>{t['checklist_title']}</h2><ul class='ck'>" + "".join(f"<li>{E(x)}</li>" for x in BEGINNER_CHECK[lang]) + "</ul>")
    h.append(f"<p class='box'><b>{t['privacy']}</b>: {E(b['common_steps']['privacy'])}</p>")
    h.append(f"<p class='meta'>{E(t['check_scope'])}</p>")
    h.append(f"<h2>{t['roadmap']}</h2><table><tr><th>{t['day']}</th><th>{t['theme']}</th><th>{t['deliverable']}</th></tr>" +
             "".join(f"<tr><td>{d['day']}</td><td>{E(d['title'])}</td><td>{E(d['deliverable'])}</td></tr>" for d in cur["days"]) + "</table>")
    for p in [x for x in b["prompts"] if x["free"]]:
        h.append(f"<h2 style='page-break-before:always'>{p['id']}｜{E(p['title'])}</h2><p>{E(p['purpose'])}</p>"
                 f"<p class='meta'>{t['ai']}: {E(' / '.join(p['ai']))} ・ {t['plan']}: {E(p['plan'])} ・ {t['verified']}: {p['last_verified']} ・ v{p['version']}</p>"
                 f"<pre>{E(level1(p, lang))}</pre>"
                 f"<h3>{t['fill_in']}</h3><ol>" + "".join(f"<li>{E(x)}</li>" for x in fill_in_labels(p)) + "</ol>"
                 f"<h3>{t['output']}</h3>{md_table_to_html(p['output_example'])}"
                 f"<h3>{t['verify']}</h3><ul class='ck'>" + "".join(f"<li>{E(v)}</li>" for v in p["verification"]) + "</ul>"
                 f"<h3>{t['cautions']}</h3><ul>" + "".join(f"<li>{E(v)}</li>" for v in p["cautions"]) + "</ul>")
    return page(t["free_title"], "".join(h), lang)


def to_pdf(html_path, pdf_path):
    if not CHROME:
        raise RuntimeError("Chrome not found")
    r = subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={pdf_path}", html_path.resolve().as_uri()], capture_output=True, text=True, timeout=180)
    if r.returncode != 0 or not Path(pdf_path).exists():
        raise RuntimeError(f"PDF failed: {r.stderr[-500:]}")


# ---------------- Webアプリ ----------------
def build_webapp(b, all_langs):
    lang = b["lang"]
    wa = ROOT / "web-app"
    sd = wa / "sample-data" / lang
    if sd.exists():
        shutil.rmtree(sd)
    shutil.copytree(ROOT / "sample-data" / lang, sd)
    media = wa / "media" / lang
    media.mkdir(parents=True, exist_ok=True)
    vfiles = {}
    for v in sorted((ROOT / "video-factory" / "renders" / lang).glob("*.mp4")):
        if v.name.endswith(".tmp.mp4"):
            continue
        shutil.copy2(v, media / v.name)
        poster = v.with_suffix(".jpg")
        vtt = v.with_suffix(".vtt")
        if poster.exists():
            shutil.copy2(poster, media / poster.name)
        if vtt.exists():
            shutil.copy2(vtt, media / vtt.name)
        vfiles[v.stem] = {"src": f"../media/{lang}/{v.name}", "poster": f"../media/{lang}/{poster.name}" if poster.exists() else "",
                          "vtt": f"../media/{lang}/{vtt.name}" if vtt.exists() else ""}
    loc = C.locales()["locales"]
    data = {"lang": lang, "langs": [{"code": l, "name": loc[l]["name"]} for l in all_langs],
            "curriculum": b["curriculum"], "common_steps": b["common_steps"], "prompts": b["prompts"], "lessons": b["lessons"],
            "video_files": vfiles, "sample_base": f"../sample-data/{lang}/",
            "sample_files": sorted(p.name for p in sd.iterdir() if p.suffix in (".csv", ".txt")),
            "footer": landing(lang)["footer"]}
    (wa / "assets" / "data").mkdir(parents=True, exist_ok=True)
    (wa / "assets" / "data" / f"{lang}.js").write_text("window.AIW=" + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")
    hreflang = "".join(f'<link rel="alternate" hreflang="{l}" href="../{l}/">' for l in all_langs) + '<link rel="alternate" hreflang="x-default" href="../en/">'
    title = b["curriculum"]["title"]
    d = loc[lang].get("dir", "ltr")
    (wa / lang).mkdir(exist_ok=True)
    (wa / lang / "index.html").write_text(
        f'<!DOCTYPE html><html lang="{lang}" dir="{d}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{E(title)} | AI WORKS</title><meta name="description" content="{E(b["curriculum"]["audience"])}">{hreflang}'
        f'<link rel="stylesheet" href="../assets/app.css"></head><body><div id="app"></div>'
        f'<noscript>JavaScript is required.</noscript><script src="../assets/data/{lang}.js"></script><script src="../assets/privacy.js"></script><script src="../assets/app.js"></script></body></html>',
        encoding="utf-8")
    return data


def build_web_root(all_langs):
    wa = ROOT / "web-app"
    links = "".join(f'<link rel="alternate" hreflang="{l}" href="{l}/">' for l in all_langs)
    (wa / "index.html").write_text(
        f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>AI WORKS</title>{links}<link rel="alternate" hreflang="x-default" href="en/">'
        '<script>(function(){var s=' + json.dumps(all_langs) + ';var l=(localStorage.getItem("aiw:lang")||navigator.language||"en").toLowerCase();'
        'var m=s.find(function(x){return l.indexOf(x.toLowerCase())===0;})||"en";location.replace(m+"/"+location.hash);})();</script></head>'
        '<body>' + " ".join(f'<a href="{l}/">{l}</a>' for l in all_langs) + '</body></html>', encoding="utf-8")


# ---------------- LP ----------------
def landing(lang):
    m = C.load_json(C.DATA / "landing.json")
    if lang == C.locales()["master"]:
        return m
    p = C.DATA / "i18n" / lang / "landing.json"
    return C.deep_merge(m, C.load_json(p)) if p.exists() else m


def fmt_price(v, cur):
    if v == 0:
        return {"JPY": "0円", "USD": "Free"}.get(cur, "0")
    return f"{v:,}円" if cur == "JPY" else f"US${v:,}"


LP_CSS = """
:root{--navy:#1B2A4A;--teal:#0F9F8F;--amber:#F2A33A;--ink:#1F2933;--muted:#5B6776;--line:#DDE2E8}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI","Hiragino Sans","Noto Sans JP",Meiryo,sans-serif;color:var(--ink);line-height:1.75}
.wrap{max-width:980px;margin:0 auto;padding:0 1.2rem}section{padding:3rem 0;border-bottom:1px solid var(--line)}
.hero{background:var(--navy);color:#fff;padding:4rem 0}.hero .eyebrow{color:var(--amber);font-weight:700}.hero h1{font-size:2.4rem;margin:.3rem 0}
.btn{display:inline-block;background:var(--teal);color:#fff;padding:.8rem 1.3rem;border-radius:8px;text-decoration:none;font-weight:700;margin:.3rem .3rem 0 0;border:0;font-size:1rem}
.btn.ghost{background:transparent;border:2px solid #fff}.btn[aria-disabled=true]{background:#9AA5B1;cursor:not-allowed}
h2{font-size:1.5rem;color:var(--navy)}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:1rem}
.card{border:1px solid var(--line);border-radius:10px;padding:1rem;background:#fff}.card.featured{border:2px solid var(--teal)}
.price{font-size:1.8rem;font-weight:800;color:var(--navy)}.note{color:var(--muted);font-size:.88rem}
table{border-collapse:collapse;width:100%}th,td{border:1px solid var(--line);padding:.5rem;text-align:start;vertical-align:top}th{background:#EEF2F6}
ol.days{columns:2;font-size:.92rem}details{border:1px solid var(--line);border-radius:8px;padding:.6rem 1rem;margin:.5rem 0}summary{font-weight:700;cursor:pointer}
footer{padding:2rem 0;color:var(--muted);font-size:.85rem}footer a{color:var(--muted)}.langs a{margin-inline-end:.6rem;color:#fff}
h1,h2,h3,p,li,td,th,a,summary{overflow-wrap:anywhere}table{table-layout:fixed}
@media(max-width:640px){.hero h1{font-size:1.7rem}ol.days{columns:1}.btn{display:block;text-align:center}}
"""


def build_landing(b, all_langs):
    lang = b["lang"]
    lp = landing(lang)
    loc = C.locales()["locales"][lang]
    cur = b["curriculum"]
    out = ROOT / "landing-page" / lang
    out.mkdir(parents=True, exist_ok=True)
    free_pdf = f"../../products/accounting/{lang}/free/AIWORKS_free_prompts_{lang}.pdf"
    app = f"../../web-app/{lang}/index.html"
    hreflang = "".join(f'<link rel="alternate" hreflang="{l}" href="../{l}/index.html">' for l in all_langs)
    langs = "".join(f'<a href="../{l}/index.html" hreflang="{l}">{E(C.locales()["locales"][l]["name"])}</a>' for l in all_langs)
    plans = ""
    for p in lp["pricing"]["plans"]:
        price = loc["prices"].get(p["key"], 0)
        plans += (f"<div class='card{' featured' if p.get('featured') else ''}'><h3>{E(p['name'])}</h3><div class='price'>{fmt_price(price, loc['currency'])}</div>"
                  f"<ul>{''.join(f'<li>{E(i)}</li>' for i in p['items'])}</ul>" +
                  (f"<a class='btn' href='{free_pdf}' data-ev='free_pdf'>{E(lp['trial']['pdf_label'])}</a>" if p["key"] == "free" else
                   f"<a class='btn' aria-disabled='true' role='button' data-ev='buy_click_{p['key']}' href='#pricing'>{E(lp['pricing']['buy_label'])}</a>") + "</div>")
    body = f"""
<header class="hero"><div class="wrap"><div class="langs">{langs}</div><p class="eyebrow">{E(lp['hero']['eyebrow'])}</p><h1>{E(lp['hero']['title'])}</h1><p>{E(lp['hero']['lead'])}</p>
<a class="btn" href="#trial">{E(lp['hero']['cta_free'])}</a><a class="btn ghost" href="#curriculum">{E(lp['hero']['cta_detail'])}</a></div></header>
<section id="problems"><div class="wrap"><h2>{E(lp['problems']['title'])}</h2><ul>{''.join(f'<li>{E(i)}</li>' for i in lp['problems']['items'])}</ul></div></section>
<section id="value"><div class="wrap"><h2>{E(lp['value']['title'])}</h2><div class="grid">{''.join(f"<div class='card'><h3>{E(i['h'])}</h3><p>{E(i['p'])}</p></div>" for i in lp['value']['items'])}</div></div></section>
<section id="before-after"><div class="wrap"><h2>{E(lp['before_after']['title'])}</h2><table><tr><th></th><th>Before</th><th>After</th></tr>{''.join(f'<tr><th>{E(r[0])}</th><td>{E(r[1])}</td><td>{E(r[2])}</td></tr>' for r in lp['before_after']['rows'])}</table><p class="note">{E(lp['before_after']['note'])}</p></div></section>
<section id="trial"><div class="wrap"><h2>{E(lp['trial']['title'])}</h2><p>{E(lp['trial']['lead'])}</p><a class="btn" href="{free_pdf}" data-ev="free_pdf">{E(lp['trial']['pdf_label'])}</a><a class="btn" href="{app}" data-ev="open_app">{E(lp['trial']['app_label'])}</a></div></section>
<section id="curriculum"><div class="wrap"><h2>{E(lp['curriculum_title'])}</h2>{''.join(f"<h3>Week {w['week']}｜{E(w['title'])}</h3><ol class='days' start='{(w['week']-1)*7+1}'>" + ''.join(f"<li>{E(d['title'])}</li>" for d in cur['days'] if d['day'] in range((w['week']-1)*7+1, w['week']*7+1)) + '</ol>' for w in cur['weeks'])}</div></section>
<section id="howto"><div class="wrap"><h2>{E(lp['howto']['title'])}</h2><ol>{''.join(f'<li>{E(s)}</li>' for s in lp['howto']['steps'])}</ol></div></section>
<section id="contents"><div class="wrap"><h2>{E(lp['contents']['title'])}</h2><ul>{''.join(f'<li>{E(i)}</li>' for i in lp['contents']['items'])}</ul><p class="note">{E(lp['contents']['status_note'])}</p></div></section>
<section id="pricing"><div class="wrap"><h2>{E(lp['pricing']['title'])}</h2><div class="grid">{plans}</div><p class="note">{E(lp['pricing']['note'])} {E(lp['pricing']['tax_note'])}</p></div></section>
<section id="faq"><div class="wrap"><h2>{E(lp['faq']['title'])}</h2>{''.join(f"<details><summary>{E(f['q'])}</summary><p>{E(f['a'])}</p></details>" for f in lp['faq']['items'])}</div></section>
<section id="buy"><div class="wrap"><a class="btn" aria-disabled="true" role="button" href="#pricing" data-ev="buy_click_bottom">{E(lp['pricing']['buy_label'])}</a></div></section>
<footer><div class="wrap"><p>{' ・ '.join(f'<a href="{k}.html">{E(v)}</a>' for k, v in lp['legal_links'].items())}</p><p>{E(lp['footer'])}</p></div></footer>
<script>document.querySelectorAll('[data-ev]').forEach(function(a){{a.addEventListener('click',function(e){{try{{var k='aiw:events',l=JSON.parse(localStorage.getItem(k)||'[]');l.push({{t:new Date().toISOString(),lang:'{lang}',ev:'lp_'+a.dataset.ev}});localStorage.setItem(k,JSON.stringify(l.slice(-2000)));}}catch(x){{}}if(a.getAttribute('aria-disabled')==='true')e.preventDefault();}});}});
try{{var k='aiw:events',l=JSON.parse(localStorage.getItem(k)||'[]');l.push({{t:new Date().toISOString(),lang:'{lang}',ev:'lp_view'}});localStorage.setItem(k,JSON.stringify(l.slice(-2000)));}}catch(x){{}}</script>"""
    d = loc.get("dir", "ltr")
    (out / "index.html").write_text(
        f'<!DOCTYPE html><html lang="{lang}" dir="{d}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{E(lp["meta_title"])}</title><meta name="description" content="{E(lp["meta_description"])}">{hreflang}'
        f'<meta property="og:title" content="{E(lp["meta_title"])}"><meta property="og:description" content="{E(lp["meta_description"])}">'
        f'<style>{LP_CSS}</style></head><body>{body}</body></html>', encoding="utf-8")
    # 法務ページ（下書き）
    legal_dir = C.DATA / "legal" / lang
    for key, label in lp["legal_links"].items():
        src = legal_dir / f"{key}.md"
        text = src.read_text(encoding="utf-8") if src.exists() else ""
        (out / f"{key}.html").write_text(
            f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">'
            f'<title>{E(label)}</title><style>{LP_CSS}</style></head><body><div class="wrap"><p><a href="index.html">← AI WORKS</a></p>{md_table_to_html(text)}</div></body></html>',
            encoding="utf-8")


# ---------------- main ----------------
def build(langs, pdf=True):
    all_langs = C.active_langs()
    report = {}
    for lang in langs:
        b = C.bundle(lang)
        # プロンプト
        pd = ROOT / "prompts" / lang
        pd.mkdir(parents=True, exist_ok=True)
        C.save_json(pd / "library.json", b["prompts"])
        t = L10N[lang]
        (pd / "PROMPTS.md").write_text(f"# {t['lib_title']}（{lang}）\n\n" + "".join(prompt_md(p, lang) for p in b["prompts"]), encoding="utf-8")
        # カリキュラム
        cd = ROOT / "curriculum" / lang
        cd.mkdir(parents=True, exist_ok=True)
        cur = b["curriculum"]
        lines = [f"# {cur['title']}", "", f"- {cur['audience']}", f"- {cur['time_per_day']}", f"- {cur['required_tools_default']}", ""]
        for w in cur["weeks"]:
            lines += [f"## Week {w['week']}｜{w['title']}", "", "| Day | Title | Deliverable | Status |", "|---|---|---|---|"]
            lines += [f"| {d['day']} | {d['title']} | {d['deliverable']} | {d.get('status','')} |" for d in cur["days"] if d["week"] == w["week"]]
            lines.append("")
        (cd / "curriculum.md").write_text("\n".join(lines), encoding="utf-8")
        # 教材
        od = ROOT / "products" / "accounting" / lang
        od.mkdir(parents=True, exist_ok=True)
        for l in b["lessons"]:
            stem = f"day{l['day']:02d}"
            (od / f"{stem}.md").write_text(lesson_md(b, l), encoding="utf-8")
            hp = od / f"{stem}.html"
            hp.write_text(lesson_html(b, l), encoding="utf-8")
            if pdf:
                to_pdf(hp, od / f"{stem}.pdf")
        fd = od / "free"
        fd.mkdir(exist_ok=True)
        fh = fd / f"AIWORKS_free_prompts_{lang}.html"
        fh.write_text(free_pdf_html(b), encoding="utf-8")
        if pdf:
            to_pdf(fh, fd / f"AIWORKS_free_prompts_{lang}.pdf")
        build_webapp(b, all_langs)
        build_landing(b, all_langs)
        report[lang] = {"prompts": len(b["prompts"]), "lessons": len(b["lessons"]),
                        "i18n": {s: sum(1 for p in b["prompts"] + b["lessons"] + b["videos"] if p.get("_i18n") == s) for s in ("master", "ok", "stale", "missing")}}
    build_web_root(all_langs)
    return report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default=",".join(C.active_langs()))
    ap.add_argument("--no-pdf", action="store_true")
    a = ap.parse_args()
    print(json.dumps(build(a.lang.split(","), pdf=not a.no_pdf), ensure_ascii=False))


if __name__ == "__main__":
    main()
