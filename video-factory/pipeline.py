#!/usr/bin/env python3
"""動画制作工場：教材データ → 台本 → 絵コンテ → 画面素材 → ナレーション → 字幕 → レンダリング
→ 品質検査 → サムネイル → 投稿文 → 保存。すべて通常のプログラムで実行（AI API 不使用）。

- 1つのマスター（data/videos/*.json, data/lessons/*.json）から言語別に生成。
- 各工程は入力ハッシュでキャッシュし、同じ入力なら再実行しない（重複生成の防止・途中再開）。
- 失敗した工程は例外で停止し、manifest に status=failed を記録する（成功扱いにしない）。

使い方:
  python3 video-factory/pipeline.py --lang ja --id short-d01
  python3 video-factory/pipeline.py --lang ja,en --all-shorts
  python3 video-factory/pipeline.py --lang ja --id explainer-d01
"""
import argparse
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import time
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "scripts"))
from aiw import content as C  # noqa: E402

FONT_FILES = {"ja": "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf", "en": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"}
FONT_CSS = {"ja": '"IPAGothic","IPAPGothic",sans-serif', "en": '"DejaVu Sans","Liberation Sans",sans-serif'}
SUB_FONT = {"ja": "IPAGothic", "en": "DejaVu Sans"}
BRAND = {"navy": "#1B2A4A", "teal": "#0F9F8F", "amber": "#F2A33A", "bg": "#F4F6F9"}
KOKORO_DIR = Path(os.environ.get("AIW_KOKORO_DIR", "/opt/tts"))
LAYOUT = {"short": (1080, 1920), "explainer": (1920, 1080)}
DURATION_RANGE = {"short": (30.0, 60.0), "explainer": (120.0, 330.0)}


def sh(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        raise RuntimeError(f"command failed: {' '.join(map(str, cmd))[:300]}\n{r.stderr[-1500:]}")
    return r.stdout


def h(obj):
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]


# ---------------- 1. 台本生成 ----------------
EXPLAINER_PHRASES = {
    "ja": {"intro": "デイ{day}。{title}。このレッスンのゴールは、{deliverable}を完成させることです。所要時間は約{minutes}分です。",
           "problem": "こんなお悩みはありませんか。{problem}", "before": "使う前は、{before}", "after": "このレッスンを終えると、{after}",
           "glossary": "まず、言葉を確認します。", "term": "{term}とは、{plain}", "points": "ポイントは{n}つです。",
           "tools": "使うのは、{tools}。{plan}", "steps": "それでは手順です。", "step": "手順{n}。{action}。{detail}",
           "demo": "これが、実際に使うプロンプトと出力の例です。プロンプトをコピーして、AIに貼り付けて送るだけです。",
           "check": "AIの答えを、そのまま使ってはいけません。確認するポイントは{n}つです。", "mistakes": "よくある失敗と、直し方です。",
           "mistake": "{problem}。そんなときは、{fix}", "privacy": "最後に大切な注意です。{privacy}",
           "cta": "練習用データとプロンプトは、ウェブアプリと教材PDFにあります。今日の成果物を完成させたら、学習進捗で完了を押しましょう。お疲れさまでした。",
           "label_problem": "こんなお悩み", "label_ba": "使う前 → 使った後", "label_glossary": "用語の説明", "label_points": "ポイント",
           "label_tools": "必要なもの", "label_steps": "操作手順", "label_demo": "デモ（再現画面）", "label_check": "検証チェックリスト",
           "label_mistakes": "よくある失敗と直し方", "label_privacy": "入力してはいけない情報", "label_cta": "今日の成果物", "day": "Day"},
    "en": {"intro": "Day {day}. {title}. The goal of this lesson is to finish: {deliverable}. It takes about {minutes} minutes.",
           "problem": "Does this sound familiar? {problem}", "before": "Before: {before}", "after": "After this lesson: {after}",
           "glossary": "First, a few key terms.", "term": "{term}: {plain}", "points": "Here are {n} key points.",
           "tools": "You'll use {tools}. {plan}", "steps": "Now, step by step.", "step": "Step {n}. {action}. {detail}",
           "demo": "Here is the actual prompt and an example of the output. Just copy the prompt, paste it into the AI, and send.",
           "check": "Never use the AI's answer as is. Here are {n} things to check.", "mistakes": "Common mistakes, and how to fix them.",
           "mistake": "{problem}. In that case: {fix}", "privacy": "One last important point. {privacy}",
           "cta": "The practice data and prompts are in the web app and the lesson PDF. When you've finished today's work, mark the lesson as done in your progress. Great job.",
           "label_problem": "Sound familiar?", "label_ba": "Before -> After", "label_glossary": "Key terms", "label_points": "Key points",
           "label_tools": "What you need", "label_steps": "Step by step", "label_demo": "Demo (re-created screen)", "label_check": "Output checklist",
           "label_mistakes": "Common mistakes", "label_privacy": "Never enter", "label_cta": "Today's result", "day": "Day"},
}


def explainer_script(b, lesson):
    P = EXPLAINER_PHRASES[b["lang"]]
    l = lesson
    mp = next((p for p in b["prompts"] if p["id"] == l["main_prompt"]), None)
    sc = [{"type": "title", "narration": P["intro"].format(day=l["day"], title=l["title"], deliverable=l["deliverable"], minutes=l["minutes"]),
           "screen": {"headline": l["title"], "sub": f"{P['day']} {l['day']}", "note": l["deliverable"]}},
          {"type": "before", "narration": P["problem"].format(problem=l["problem"]) + " " + P["before"].format(before=l["before"]),
           "screen": {"headline": P["label_problem"], "bullets": [l["problem"], l["before"]]}},
          {"type": "result", "narration": P["after"].format(after=l["after"]), "screen": {"headline": P["label_ba"], "bullets": [l["after"]]}},
          {"type": "before", "narration": P["glossary"] + " " + " ".join(P["term"].format(**g) for g in l["glossary"]),
           "screen": {"headline": P["label_glossary"], "bullets": [f"{g['term']}: {g['plain']}" for g in l["glossary"]]}},
          {"type": "before", "narration": P["points"].format(n=len(l["key_points"])) + " " + " ".join(l["key_points"]),
           "screen": {"headline": P["label_points"], "bullets": l["key_points"]}},
          {"type": "result", "narration": P["tools"].format(tools="、".join(l["tools"]) if b["lang"] == "ja" else ", ".join(l["tools"]), plan=l["plan"]),
           "screen": {"headline": P["label_tools"], "bullets": l["tools"] + [l["plan"]]}}]
    steps = l["steps"]
    for i in range(0, len(steps), 3):
        chunk = steps[i:i + 3]
        sc.append({"type": "steps", "narration": (P["steps"] + " " if i == 0 else "") + " ".join(P["step"].format(n=i + j + 1, action=s["action"], detail=s["detail"]) for j, s in enumerate(chunk)),
                   "screen": {"headline": P["label_steps"], "bullets": [f"{i + j + 1}. {s['action']}" for j, s in enumerate(chunk)]}})
    if mp:
        rows = parse_md_table(mp["output_example"])
        sc.append({"type": "demo", "narration": P["demo"], "screen": {"label": P["label_demo"], "user": level1(mp, b["lang"]), "ai_table": rows[:6]}})
    sc.append({"type": "before", "narration": P["check"].format(n=len(l["checklist"])) + " " + " ".join(l["checklist"]),
               "screen": {"headline": P["label_check"], "bullets": ["□ " + c for c in l["checklist"]]}})
    sc.append({"type": "before", "narration": P["mistakes"] + " " + " ".join(P["mistake"].format(**m) for m in l["mistakes"][:2]),
               "screen": {"headline": P["label_mistakes"], "bullets": [f"{m['problem']} → {m['fix']}" for m in l["mistakes"][:2]]}})
    sc.append({"type": "before", "narration": P["privacy"].format(privacy=b["common_steps"]["privacy"]),
               "screen": {"headline": P["label_privacy"], "bullets": [b["common_steps"]["privacy"]]}})
    sc.append({"type": "cta", "narration": P["cta"], "screen": {"headline": P["label_cta"], "sub": l["deliverable"], "note": "AI WORKS"}})
    return {"id": l["videos"]["explainer"], "kind": "explainer", "lesson": l["id"], "title": f"{P['day']} {l['day']}｜{l['title']}",
            "version": l["version"], "scenes": sc, "caption": l["after"], "hashtags": [], "cta": "", "target": "", "purpose": "教材内の解説動画" if b["lang"] == "ja" else "Lesson explainer", "hypothesis": ""}


def level1(p, lang):
    return re.sub(r"\{\{(\w+)\}\}", "【ここに入力】" if lang == "ja" else "[PASTE HERE]", p["template"])


def parse_md_table(text):
    rows = []
    for line in text.split("\n"):
        s = line.strip()
        if s.startswith("|") and not set(s) <= set("|-: "):
            rows.append([c.strip() for c in s.strip("|").split("|")])
        elif rows:
            break
    return rows


def load_video(lang, vid):
    b = C.bundle(lang)
    if vid.startswith("explainer-"):
        l = next(x for x in b["lessons"] if x["videos"]["explainer"] == vid)
        return b, explainer_script(b, l)
    return b, next(v for v in b["videos"] if v["id"] == vid)


# ---------------- 2. 絵コンテ（画面）HTML ----------------
def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def nl(s):
    return esc(s).replace("\n", "<br>")


def scene_steps(scene):
    t, s = scene["type"], scene["screen"]
    if t in ("before", "result", "steps") and s.get("bullets"):
        return len(s["bullets"]) + (1 if s.get("big") else 0)
    if t == "demo":
        return 1 + max(1, len(s.get("ai_table", [])))
    return 1


def scene_html(scene, step, kind, lang, label, total_steps):
    W, H = LAYOUT[kind]
    s, t = scene["screen"], scene["type"]
    vert = kind == "short"
    fs = 1.0 if vert else 0.78
    css = f"""
    *{{box-sizing:border-box;margin:0;padding:0}}
    body{{width:{W}px;height:{H}px;overflow:hidden;font-family:{FONT_CSS[lang]};background:{BRAND['bg']};color:#1F2933}}
    .top{{position:absolute;top:0;left:0;right:0;height:{150 if vert else 96}px;background:{BRAND['navy']};color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 56px;font-size:{40*fs}px;font-weight:700;letter-spacing:.06em}}
    .top .lab{{color:{BRAND['amber']};font-size:{34*fs}px}}
    .stage{{position:absolute;left:64px;right:64px;top:{220 if vert else 140}px;bottom:{520 if vert else 190}px;display:flex;flex-direction:column;justify-content:center;gap:{36*fs}px}}
    .fit{{overflow:hidden}}
    h1{{font-size:{(96 if t in ('hook','cta','title') else 70)*fs}px;line-height:1.3;color:{BRAND['navy']};font-weight:800}}
    .sub{{font-size:{46*fs}px;color:{BRAND['teal']};font-weight:700}}
    .note{{font-size:{38*fs}px;color:#5B6776}}
    ul{{list-style:none;display:flex;flex-direction:column;gap:{26*fs}px}}
    li{{font-size:{50*fs}px;line-height:1.4;background:#fff;border-left:12px solid {BRAND['teal']};padding:{22*fs}px {30*fs}px;border-radius:14px;box-shadow:0 4px 14px rgba(0,0,0,.06)}}
    li.hide{{visibility:hidden}}
    .big{{font-size:{110*fs}px;font-weight:900;color:{BRAND['teal']}}}
    .badge{{display:inline-block;background:{BRAND['amber']};color:#1F2933;font-size:{34*fs}px;font-weight:700;padding:8px 20px;border-radius:99px;align-self:flex-start}}
    .chat{{display:flex;flex-direction:column;gap:{24*fs}px}}
    .bubble{{border-radius:22px;padding:{24*fs}px {28*fs}px;font-size:{(30 if vert else 26)}px;line-height:1.45;white-space:normal}}
    .user{{background:#E7EEF8;align-self:flex-end;max-width:94%;max-height:{470 if vert else 300}px;overflow:hidden;-webkit-mask-image:linear-gradient(#000 80%,transparent)}}
    .ai{{background:#fff;border:2px solid #DDE2E8;align-self:flex-start;width:100%}}
    table{{border-collapse:collapse;width:100%;font-size:{(34 if vert else 26)}px}}
    td,th{{border:2px solid #DDE2E8;padding:{10*fs}px {14*fs}px;text-align:left}}th{{background:#EEF2F6}}
    tr.hide{{visibility:hidden}}
    .arrow{{font-size:{120*fs}px;color:{BRAND['amber']};text-align:center}}
    .cta h1{{color:{BRAND['navy']}}}
    """
    body = ""
    if t in ("hook", "title", "cta"):
        body = f"<h1 class='fit'>{nl(s.get('headline',''))}</h1>"
        if s.get("sub"):
            body += f"<div class='sub fit'>{nl(s['sub'])}</div>"
        if s.get("note"):
            body += f"<div class='note fit'>{nl(s['note'])}</div>"
        if t == "cta":
            body += "<div class='arrow'>↓</div>" if vert else ""
    elif t in ("before", "result", "steps"):
        body = f"<h1 class='fit'>{nl(s.get('headline',''))}</h1>"
        shown = step + 1
        if s.get("big"):
            body += f"<div class='big fit'>{nl(s['big'])}</div>"
            shown -= 1
        body += "<ul>" + "".join(f"<li class='fit{'' if i < shown else ' hide'}'>{nl(x)}</li>" for i, x in enumerate(s.get("bullets", []))) + "</ul>"
    elif t == "demo":
        rows = s.get("ai_table", [])
        body = f"<span class='badge'>{esc(s.get('label',''))}</span><div class='chat'><div class='bubble user fit'>{nl(s.get('user',''))}</div>"
        if step >= 1 and rows:
            body += "<div class='bubble ai'><table>" + "".join(
                "<tr class='{}'>".format("" if i <= step else "hide") + "".join((f"<th>{esc(c)}</th>" if i == 0 else f"<td>{esc(c)}</td>") for c in r) + "</tr>"
                for i, r in enumerate(rows)) + "</table></div>"
        body += "</div>"
    return f"<!DOCTYPE html><html lang='{lang}'><head><meta charset='utf-8'><style>{css}</style></head><body><div class='top'><span>AI WORKS</span><span class='lab'>{esc(label)}</span></div><div class='stage {t}'>{body}</div>{AUTOFIT_JS}</body></html>"


# 翻訳で文字量が増えた場合に、はみ出さないよう文字サイズを最大30%まで自動縮小する（縮小後もはみ出せばQCで不合格）
AUTOFIT_JS = """<script>(function(){var st=document.querySelector('.stage');if(!st)return;var els=[].slice.call(st.querySelectorAll('h1,li,.sub,.note,.bubble,table,.big'));
var base=els.map(function(e){return parseFloat(getComputedStyle(e).fontSize);});var k=1;
while(st.scrollHeight>st.clientHeight+1&&k>0.7){k-=0.03;els.forEach(function(e,i){e.style.fontSize=(base[i]*k)+'px';});}})();</script>"""

OVERFLOW_JS = """() => { const out=[]; const W=innerWidth, H=innerHeight;
 document.querySelectorAll('.fit, li, h1, .bubble.ai, table').forEach(e=>{ const r=e.getBoundingClientRect();
   if (e.classList.contains('hide')) return;
   if (e.scrollHeight>e.clientHeight+2 && !e.classList.contains('user')) out.push('clipped:'+e.tagName+':'+e.textContent.slice(0,30));
   if (r.right>W+1||r.bottom>H-%d||r.left<-1) out.push('outside:'+e.tagName+':'+e.textContent.slice(0,30)); });
 const st=document.querySelector('.stage'); if (st && st.scrollHeight>st.clientHeight+2) out.push('stage_overflow');
 return out; }"""


def render_frames(scenes, kind, lang, label, out_dir):
    from playwright.sync_api import sync_playwright
    W, H = LAYOUT[kind]
    out_dir.mkdir(parents=True, exist_ok=True)
    frames, issues = [], []
    safe_bottom = 380 if kind == "short" else 120  # 字幕・SNS UI 領域
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=os.environ.get("AIW_CHROME", "/usr/bin/google-chrome"), args=["--no-sandbox"])
        pg = br.new_page(viewport={"width": W, "height": H})
        for si, sc in enumerate(scenes):
            n = scene_steps(sc)
            fl = []
            for st in range(n):
                pg.set_content(scene_html(sc, st, kind, lang, label, n))
                pg.evaluate("document.fonts.ready")
                if st == n - 1:
                    for msg in pg.evaluate(OVERFLOW_JS % safe_bottom):
                        issues.append(f"scene{si+1}:{msg}")
                fp = out_dir / f"s{si+1:02d}_{st+1:02d}.png"
                pg.screenshot(path=str(fp))
                fl.append(fp)
            frames.append(fl)
        br.close()
    return frames, issues


# ---------------- 3. ナレーション ----------------
def tts_clean(text, lang):
    t = text.replace("→", "、" if lang == "ja" else ", then ").replace("／", "、").replace("｜", "、").replace("☑", "")
    t = re.sub(r"[「」『』【】]", "", t) if lang == "ja" else t
    return t.replace("\n", " ").strip()


FORMULA = re.compile(r"=\s*[A-Z]+[A-Z0-9()+\-*/:]*")
FORMULA_READ = {"+": "プラス", "-": "マイナス", "*": "かける", "/": "スラッシュ", ":": "から", "SUM": "サム", "AVERAGE": "アベレージ"}


# 数式・範囲・日付の記号の読み（数字や語にはさまれたときだけ直す。ファイル名・請求書番号の「-」は対象外）
NUM = r"\d[\d,]*(?:\.\d+)?"
MARK_READ = {
    "ja": [  # Open JTalk は「＝」「−」「〜」「/」を読み飛ばし、記号としての「×」を「かける」と読む
        (re.compile(rf"({NUM}円)/時間"), r"1時間あたり\1"),
        (re.compile(r"(?<![\d/])(1[0-2]|[1-9])/(3[01]|[12]\d|[1-9])(?![\d/])"), r"\1月\2日"),
        (re.compile(r"×(?=（)"), "バツ"),
        (re.compile(r"(?<=[\dA-Z])〜(?=[\dA-Z])"), "から"),
        (re.compile(r"\s*＝\s*"), "イコール"),
        (re.compile(r"−"), "マイナス"),
    ],
    "en": [  # Kokoro は前後が空白の「-」を読み飛ばし、数字にはさまれた「-」を dash、記号としての「×」を times と読む
        (re.compile(r"×(?= \()"), "with a cross"),
        (re.compile(r"(\brows? \d+)-(?=\d)"), r"\1 to "),
        (re.compile(r"(?<=\.\d\d)-(?=\d[\d,]*\.\d\d)"), " minus "),
        (re.compile(r"(?<=\s)-\s?(?=\d[\d,]*\.\d\d)"), "minus "),
        (re.compile(r"(?<=\w) - (?=\w)"), " minus "),
    ],
}


def mark_readings(scenes, lang):
    """MARK_READ で読みが変わるナレーション。入力ハッシュに入れ、読みが変わった動画だけを再生成させる。"""
    return [tts_reading(s["narration"], lang) for s in scenes if any(p.search(tts_clean(s["narration"], lang)) for p, _ in MARK_READ.get(lang, []))]


def tts_reading(text, lang):
    """音声に渡す文だけを読みに直す（字幕は元の式のまま）。音声合成が記号を読み飛ばす・取り違えるため。"""
    t = tts_clean(text, lang)
    if lang == "en":  # 英語の音声は「=」「+」を読むが、引き算の「-」と範囲の「:」を読み飛ばす
        t = FORMULA.sub(lambda m: m.group(0).replace("-", " minus ").replace(":", " to ").replace("SUM(", "sum of ("), t)
    elif lang == "ja":
        parts = lambda m: re.findall(r"[A-Z]+\d+|[A-Z]+|\d+|[+\-*/:]", m.group(0))  # noqa: E731
        t = FORMULA.sub(lambda m: "イコール、" + "".join(FORMULA_READ.get(x, x) + "、" for x in parts(m)), t)
    for pat, rep in MARK_READ.get(lang, []):
        t = pat.sub(rep, t)
    return t


_kokoro = None


def tts(text, lang, path, voice):
    import numpy as np
    text = tts_reading(text, lang)
    if lang == "ja":
        import pyopenjtalk
        x, sr = pyopenjtalk.tts(text, speed=1.08)
        x = np.clip(x, -32768, 32767).astype(np.int16)
    else:
        global _kokoro
        from kokoro_onnx import Kokoro
        if _kokoro is None:
            _kokoro = Kokoro(str(KOKORO_DIR / "kokoro-v1.0.onnx"), str(KOKORO_DIR / "voices-v1.0.bin"))
        y, sr = _kokoro.create(text, voice=voice.get("voice", "af_heart"), speed=1.0, lang=voice.get("lang", "en-us"))
        x = (np.clip(y, -1, 1) * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(x.tobytes())
    return len(x) / sr


# ---------------- 4. 字幕 ----------------
def sub_width(s):
    """字幕の見た目の幅（全角＝1、半角＝0.5）。"""
    return sum(0.5 if ord(ch) < 128 else 1 for ch in s)


def split_sub_ja(text, maxw=17, hardw=19):
    """日本語字幕を最大2行の表示単位に分ける。ファイル名・金額・英単語（半角の連続＋直後の単位）・カタカナ語の途中では切らない。"""
    particles, closing = "はをにがのでともへ", "、。！？）」』】・ゃゅょっーぁぃぅぇぉャュョッァィゥェォ"

    def script(ch):
        for name, pat in (("hira", "[ぁ-ん]"), ("kata", "[ァ-ヶー]"), ("kanji", "[一-龥々]")):
            if re.match(pat, ch):
                return name
        return "other"

    def penalty(a, b):
        """a と b の間で切ったときの読みにくさ（小さいほど自然）。文節の切れ目＝ひらがなの後に漢字・カタカナ・英数字が来る所を優先。"""
        if a in "、。！？ " or b == " ":
            return 0
        sa, sb = script(a[-1]), script(b[0])
        if sb == "hira":
            return 3 if a in particles else 9
        if sa == "hira":
            return 6 if a in "おご" else 1
        return 1 if a == "・" else 7 if sa == sb == "kanji" else 4

    def units(t):
        return re.findall(r"[!-~]+[円月日年時分件名本行個人％]?|.", t)

    def breaks(us):
        """区切ってよい位置 (位置, 優先度0が最良) を返す。"""
        out = []
        for k in range(1, len(us)):
            a, b = us[k - 1], us[k]
            if b[0] in closing or a in "（「『【" or script(a[-1]) == script(b[0]) == "kata":
                continue
            out.append((k, penalty(a, b)))
        return out

    def wrap(us):
        """1〜2行に収まれば表示文字列、収まらなければ None。"""
        s = "".join(us).strip()
        if sub_width(s) <= maxw:
            return s
        best = None
        for k, pen in breaks(us):
            a, b = "".join(us[:k]).strip(), "".join(us[k:]).strip()
            wa, wb = sub_width(a), sub_width(b)
            if max(wa, wb) <= hardw and a and b:
                score = abs(wa - wb) / 2 + pen + (3 if max(wa, wb) > maxw else 0)
                if best is None or score < best[0]:
                    best = (score, a + "\\N" + b)
        return best[1] if best else None

    chunks, cur = [], []
    for part in re.split(r"(?<=[。、！？])", text):
        us = units(part)
        if not us:
            continue
        if wrap(cur + us) is not None:
            cur = cur + us
            continue
        if cur:
            chunks.append(cur)
        while wrap(us) is None:
            fit = [(k, pen) for k, pen in breaks(us) if wrap(us[:k]) is not None]
            if not fit:  # 1語だけで2行を超える場合（通常は起きない）
                break
            k = max(fit, key=lambda x: x[0] - 2 * x[1])[0]
            chunks.append(us[:k])
            us = us[k:]
        cur = us
    if cur:
        chunks.append(cur)
    return [("".join(c).strip(), wrap(c) or "".join(c).strip()) for c in chunks if "".join(c).strip()]


def split_sub(text, lang):
    text = tts_clean(text, lang)
    if lang == "ja":
        return split_sub_ja(text)
    maxc = 37
    parts = [p for p in re.split(r"(?<=[.,!?;:])\s+", text) if p.strip()]
    chunks, cur = [], ""
    for p in parts:
        if len(cur) + len(p) <= maxc * 2:
            cur += (" " if cur else "") + p
        else:
            if cur:
                chunks.append(cur)
            while len(p) > maxc * 2:
                cut = p.rfind(" ", 0, maxc * 2) if p.rfind(" ", 0, maxc * 2) > 0 else maxc * 2
                chunks.append(p[:cut].strip())
                p = p[cut:].strip()
            cur = p
    if cur:
        chunks.append(cur)

    def wrap(c):
        if len(c) <= maxc:
            return c
        spaces = [i for i, ch in enumerate(c) if ch == " "]
        if not spaces:
            return c
        sp = min(spaces, key=lambda i: max(i, len(c) - i - 1))
        return c[:sp] + "\\N" + c[sp + 1:]
    return [(c, wrap(c)) for c in chunks]


def ts_ass(t):
    cs = int(round(t * 100))
    return f"{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}"


def ts_vtt(t, sep="."):
    ms = int(round(t * 1000))
    return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d}{sep}{ms%1000:03d}"


def build_subs(scenes, starts, durs, lang, kind):
    cues = []
    for sc, st0, d in zip(scenes, starts, durs):
        chunks = split_sub(sc["narration"], lang)
        total = sum(len(c[0]) for c in chunks) or 1
        t = st0
        for raw, wrapped in chunks:
            dt = d * len(raw) / total
            cues.append((t, t + dt, raw, wrapped))
            t += dt
    W, H = LAYOUT[kind]
    size, mv = (62, 430) if kind == "short" else (48, 50)
    ass = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 2", "",
           "[V4+ Styles]", "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           f"Style: Default,{SUB_FONT[lang]},{size},&H00FFFFFF,&H00FFFFFF,&H00000000,&HB0202A3A,1,0,0,0,100,100,0,0,3,12,0,2,70,70,{mv},1", "",
           "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    vtt = ["WEBVTT", ""]
    srt = []
    for i, (a, b, raw, wrapped) in enumerate(cues, 1):
        ass.append(f"Dialogue: 0,{ts_ass(a)},{ts_ass(b)},Default,,0,0,0,,{wrapped}")
        vtt += [f"{ts_vtt(a)} --> {ts_vtt(b)}", wrapped.replace("\\N", "\n"), ""]
        srt += [str(i), f"{ts_vtt(a, ',')} --> {ts_vtt(b, ',')}", wrapped.replace("\\N", "\n"), ""]
    return cues, "\n".join(ass) + "\n", "\n".join(vtt), "\n".join(srt)


# ---------------- 5. 品質検査 ----------------
def glyph_missing(text, font_file):
    from fontTools.ttLib import TTFont
    cmap = TTFont(font_file, fontNumber=0).getBestCmap()
    return sorted({ch for ch in text if not ch.isspace() and ord(ch) not in cmap and ch not in "\\N"})


def qc_video(mp4, kind, lang, cues, audio_len, overflow, all_text):
    info = json.loads(sh(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(mp4)]))
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    a = [s for s in info["streams"] if s["codec_type"] == "audio"]
    dur = float(info["format"]["duration"])
    W, H = LAYOUT[kind]
    lo, hi = DURATION_RANGE[kind]
    loud = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", str(mp4), "-af", "ebur128", "-f", "null", "-"], ) if False else \
        subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(mp4), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", loud)
    lufs = float(m[-1]) if m else None
    missing = glyph_missing(all_text, FONT_FILES[lang])
    line_max = max((sub_width if lang == "ja" else len)(x) for c in cues for x in c[3].split("\\N"))
    checks = {
        "resolution": {"ok": (v["width"], v["height"]) == (W, H), "value": f"{v['width']}x{v['height']}"},
        "codec": {"ok": v["codec_name"] == "h264" and v.get("pix_fmt") == "yuv420p", "value": f"{v['codec_name']}/{v.get('pix_fmt')}"},
        "audio_stream": {"ok": bool(a) and a[0]["codec_name"] == "aac", "value": a[0]["codec_name"] if a else None},
        "duration": {"ok": lo <= dur <= hi, "value": round(dur, 2), "range": [lo, hi]},
        "subtitle_audio_sync": {"ok": abs(cues[-1][1] - audio_len) < 0.8, "value": {"last_cue_end": round(cues[-1][1], 2), "audio_end": round(audio_len, 2)}},
        "subtitle_line_length": {"ok": line_max <= (19 if lang == "ja" else 46), "value": line_max},
        "text_overflow": {"ok": not overflow, "value": overflow},
        "glyph_coverage": {"ok": not missing, "value": missing},
        "mojibake": {"ok": "\ufffd" not in all_text, "value": None},
        "loudness_lufs": {"ok": lufs is not None and -18.5 <= lufs <= -12.5, "value": lufs},
    }
    return {"pass": all(c["ok"] for c in checks.values()), "checks": checks}


# ---------------- 6. レンダリング ----------------
def produce(lang, vid, force=False):
    t0 = time.time()
    timings = {}
    b, video = load_video(lang, vid)
    kind = video["kind"]
    loc = b["locale"]
    # sub：日本語字幕の区切り方の版。変えると日本語版だけが次の video ジョブで再生成される
    marks = mark_readings(video["scenes"], lang)
    key = h({"video": video, "kind": kind, "v": 3, "tts": loc.get("tts"), **({"sub": 2} if lang == "ja" else {}), **({"reading": marks} if marks else {})})
    out = HERE / "renders" / lang
    out.mkdir(parents=True, exist_ok=True)
    mp4 = out / f"{vid}.mp4"
    man_p = out / f"{vid}.manifest.json"
    if not force and man_p.exists() and mp4.exists():
        man = json.loads(man_p.read_text())
        if man.get("input_hash") == key and man.get("status") == "passed":
            return {"id": vid, "lang": lang, "status": "skipped_unchanged", "input_hash": key}
    man = {"id": vid, "lang": lang, "kind": kind, "input_hash": key, "status": "running", "started": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    man_p.write_text(json.dumps(man, ensure_ascii=False, indent=1))
    try:
        # 台本・絵コンテ
        t = time.time()
        sb_dir = HERE / "storyboards" / lang
        sb_dir.mkdir(parents=True, exist_ok=True)
        (sb_dir / f"{vid}.json").write_text(json.dumps(video, ensure_ascii=False, indent=1), encoding="utf-8")
        (sb_dir / f"{vid}.md").write_text(f"# {video['title']}\n\n" + "\n".join(
            f"## Scene {i+1} ({s['type']})\n- 画面: {json.dumps(s['screen'], ensure_ascii=False)}\n- ナレーション: {s['narration']}\n" for i, s in enumerate(video["scenes"])), encoding="utf-8")
        timings["script_storyboard"] = round(time.time() - t, 2)
        # ナレーション
        t = time.time()
        nd = HERE / "narration" / lang / vid
        nd.mkdir(parents=True, exist_ok=True)
        durs = []
        for i, sc in enumerate(video["scenes"]):
            durs.append(tts(sc["narration"], lang, nd / f"s{i+1:02d}.wav", loc.get("tts", {})))
        gap = 0.35
        timings["narration"] = round(time.time() - t, 2)
        # 字幕
        starts, acc = [], 0.0
        for d in durs:
            starts.append(acc)
            acc += d + gap
        total = acc
        cues, ass, vtt, srt = build_subs(video["scenes"], starts, durs, lang, kind)
        sd = HERE / "subtitles" / lang
        sd.mkdir(parents=True, exist_ok=True)
        (sd / f"{vid}.ass").write_text(ass, encoding="utf-8")
        (sd / f"{vid}.srt").write_text(srt, encoding="utf-8")
        (out / f"{vid}.vtt").write_text(vtt, encoding="utf-8")
        # 画面素材
        t = time.time()
        label = video["title"] if kind == "explainer" else ("Day " + video["lesson"][-2:].lstrip("0"))
        fdir = HERE / "work" / lang / vid
        frames, overflow = render_frames(video["scenes"], kind, lang, label if kind == "short" else "Day " + video["lesson"][-2:].lstrip("0"), fdir)
        timings["frames"] = round(time.time() - t, 2)
        # 映像タイムライン（各シーンの段階表示をナレーション尺の80%に配分）
        t = time.time()
        lines = []
        for fl, d in zip(frames, durs):
            span = d + gap
            if len(fl) == 1:
                lines += [f"file '{fl[0]}'", f"duration {span:.3f}"]
            else:
                head = span * 0.8 / len(fl)
                for k, f in enumerate(fl):
                    lines += [f"file '{f}'", f"duration {head if k < len(fl)-1 else span - head*(len(fl)-1):.3f}"]
        lines.append(f"file '{frames[-1][-1]}'")
        (fdir / "concat.txt").write_text("\n".join(lines) + "\n")
        # 音声タイムライン
        alist = []
        for i in range(len(durs)):
            alist += [f"file '{nd / f's{i+1:02d}.wav'}'", f"file '{nd / 'gap.wav'}'"]
        sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=mono", "-t", str(gap), str(nd / "gap.wav")])
        norm = []
        for i in range(len(durs)):
            src = nd / f"s{i+1:02d}.wav"
            dst = nd / f"n{i+1:02d}.wav"
            sh(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-ar", "48000", "-ac", "1", str(dst)])
            norm += [f"file '{dst}'", f"file '{nd / 'gap.wav'}'"]
        (nd / "alist.txt").write_text("\n".join(norm) + "\n")
        sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(nd / "alist.txt"), "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "48000", str(nd / "full.wav")])
        tmp = out / f"{vid}.tmp.mp4"
        fontsdir = str(Path(FONT_FILES[lang]).parent)
        sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(fdir / "concat.txt"), "-i", str(nd / "full.wav"),
            "-vf", f"fps=30,format=yuv420p,ass={sd / f'{vid}.ass'}:fontsdir={fontsdir}", "-c:v", "libx264", "-preset", "medium", "-crf", "22",
            "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(tmp)])
        tmp.replace(mp4)
        timings["render"] = round(time.time() - t, 2)
        # 品質検査
        t = time.time()
        all_text = "".join(s["narration"] + json.dumps(s["screen"], ensure_ascii=False) for s in video["scenes"])
        qc = qc_video(mp4, kind, lang, cues, total - gap, overflow, all_text)
        timings["qc"] = round(time.time() - t, 2)
        # サムネイル
        thumb_scene = {"type": "hook", "screen": {"headline": video["scenes"][0]["screen"].get("headline", video["title"]), "sub": video["title"] if kind == "explainer" else video["scenes"][0]["screen"].get("sub", "")}}
        tf, _ = render_frames([thumb_scene], kind, lang, label, fdir / "thumb")
        sh(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tf[0][0]), "-q:v", "3", str(out / f"{vid}.jpg")])
        # 投稿文
        post_dir = ROOT / "marketing" / "posts" / lang
        post_dir.mkdir(parents=True, exist_ok=True)
        credit = loc.get("tts", {}).get("credit", "")
        post = {"id": vid, "lang": lang, "title": video["title"], "caption": video.get("caption", ""), "hashtags": video.get("hashtags", []),
                "cta": video.get("cta", ""), "target": video.get("target", ""), "purpose": video.get("purpose", ""), "hypothesis": video.get("hypothesis", ""),
                "credit": credit, "video": f"video-factory/renders/{lang}/{vid}.mp4", "thumbnail": f"video-factory/renders/{lang}/{vid}.jpg",
                "publish_status": "not_published (requires owner approval: APPROVALS.json A-004)", "platforms": loc.get("sns", [])}
        (post_dir / f"{vid}.json").write_text(json.dumps(post, ensure_ascii=False, indent=1), encoding="utf-8")
        (post_dir / f"{vid}.md").write_text(
            f"# {post['title']}\n\n- 対象顧客 / Target: {post['target']}\n- 投稿目的 / Purpose: {post['purpose']}\n- 検証する仮説 / Hypothesis: {post['hypothesis']}\n"
            f"- CTA: {post['cta']}\n- 公開状態: {post['publish_status']}\n\n## 投稿本文 / Caption\n\n{post['caption']}\n\n{' '.join(post['hashtags'])}\n\n{credit}\n", encoding="utf-8")
        cpu = os.times()
        man.update({"status": "passed" if qc["pass"] else "qc_failed", "finished": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                    "duration_sec": round(total - gap, 2), "scenes": len(video["scenes"]), "frames": sum(len(f) for f in frames),
                    "wall_sec": round(time.time() - t0, 2), "cpu_sec_process": round(cpu.user + cpu.system, 2), "timings": timings, "qc": qc,
                    "external_cost_jpy": 0, "cost_note": "外部API・有料素材なし。計算資源はClaude Codeクラウド環境（既存契約内）。",
                    "files": {"mp4": str(mp4.relative_to(ROOT)), "thumbnail": f"video-factory/renders/{lang}/{vid}.jpg", "vtt": f"video-factory/renders/{lang}/{vid}.vtt",
                              "ass": f"video-factory/subtitles/{lang}/{vid}.ass", "storyboard": f"video-factory/storyboards/{lang}/{vid}.md"}})
    except Exception as e:  # 失敗を成功として記録しない
        man.update({"status": "failed", "error": str(e)[-2000:], "wall_sec": round(time.time() - t0, 2), "timings": timings})
        man_p.write_text(json.dumps(man, ensure_ascii=False, indent=1))
        raise
    man_p.write_text(json.dumps(man, ensure_ascii=False, indent=1))
    return man


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default="ja")
    ap.add_argument("--id", default="")
    ap.add_argument("--all-shorts", action="store_true")
    ap.add_argument("--all-explainers", action="store_true")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    results = []
    crashed = False
    for lang in a.lang.split(","):
        ids = [x for x in a.id.split(",") if x]
        if a.all_shorts:
            ids += [p.stem for p in sorted((C.DATA / "videos").glob("short-*.json"))]
        if a.all_explainers:
            ids += [l["videos"]["explainer"] for l in C.bundle(lang)["lessons"]]
        for vid in ids:
            try:
                r = produce(lang, vid, force=a.force)
            except Exception as e:  # 1本の失敗で全体を止めず、終了コードで失敗を返す
                crashed = True
                r = {"id": vid, "lang": lang, "status": "failed", "error": str(e)[-300:]}
            results.append({k: r.get(k) for k in ("id", "lang", "status", "duration_sec", "wall_sec")} | {"failed_checks": [k for k, v in r.get("qc", {}).get("checks", {}).items() if not v["ok"]]})
            print(json.dumps(results[-1], ensure_ascii=False), flush=True)
    bad = [r for r in results if r["status"] not in ("passed", "skipped_unchanged")]
    # 1 = 例外（再試行の価値あり） / 4 = 品質検査不合格（同じ入力で再試行しても結果は同じ）
    sys.exit(1 if crashed else (4 if bad else 0))


if __name__ == "__main__":
    main()
