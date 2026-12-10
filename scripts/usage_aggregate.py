#!/usr/bin/env python3
"""利用状況・フィードバックの匿名集計（T-009）。

入力：analytics/inbox/*.json（Webアプリの送信内容、または admin.html の「匿名集計をJSONで書き出す」）
      1ファイルに1件または配列。schema=aiw-usage/1 のみ受け付ける。
出力：analytics/usage_summary.json（言語別合計・プロンプト別・Day別の到達率・検索0件数・却下件数）

受信側でも個人情報を入れないよう、厳密に検査する（多重防御）：
 - 許可したキー・イベント名・プロンプトID形式・Day 1〜28 以外は、そのファイルごと却下
 - ご意見本文はメール・電話番号・URL・長い数字を再度伏せ字にし、500文字で切る
 - 件数が MIN_CELL 未満のプロンプト別・Day別の値は「<3」と表示（少数の利用者の特定を避ける）
サーバー（受信先）はまだ無い。契約・認証は承認事項 A-011。この集計は受信先に依存しない。
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INBOX = ROOT / "analytics" / "inbox"
OUT = ROOT / "analytics" / "usage_summary.json"
SCHEMA = "aiw-usage/1"
MIN_CELL = 3
EVENTS = {"page", "view_prompt", "build_prompt", "copy", "favorite", "view_lesson", "progress", "quiz", "search", "feedback"}
LP_EVENT = re.compile(r"^lp_[a-z_]{1,20}$")
PROMPT_ID = re.compile(r"^[A-Z]{3}-\d{3}$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LESSON_KEYS = EVENTS | {"done", "quiz_score", "quiz_total"}
USAGE_KEYS = {"schema", "lang", "from", "to", "counts", "prompts", "lessons", "search_no_result"}
FEEDBACK_KEYS = {"schema", "lang", "kind", "date", "text"}


def langs():
    return set(json.loads((ROOT / "data" / "locales.json").read_text(encoding="utf-8")).get("locales", {}).keys()) or {"ja", "en"}


def mask(text):
    t = re.sub(r"[\w.+-]+@[\w-]+(\.[\w-]+)+", "[メール]", str(text))
    t = re.sub(r"https?://\S+|www\.\S+", "[URL]", t, flags=re.I)
    t = re.sub(r"\+?\d[\d\s\-()（）‐－]{8,}\d", "[番号]", t)
    t = re.sub(r"\d{6,}", "[番号]", t)
    return t[:500]


def _count(v):
    return isinstance(v, int) and not isinstance(v, bool) and 0 <= v <= 1_000_000


def _event_ok(e):
    return e in EVENTS or bool(LP_EVENT.match(e))


def validate(rec, allowed_langs):
    """問題があれば理由（文字列）、なければ None。"""
    if not isinstance(rec, dict) or rec.get("schema") != SCHEMA:
        return "schema"
    if rec.get("lang") not in allowed_langs:
        return "lang"
    if rec.get("kind") == "feedback":
        if set(rec) - FEEDBACK_KEYS: return "feedback keys"
        if not isinstance(rec.get("text"), str) or not DATE.match(str(rec.get("date", ""))): return "feedback fields"
        return None
    if set(rec) - USAGE_KEYS: return "unknown keys"
    for k in ("from", "to"):
        if rec.get(k) is not None and not DATE.match(str(rec[k])): return "date"
    c = rec.get("counts", {})
    if not isinstance(c, dict) or not all(_event_ok(k) and _count(v) for k, v in c.items()): return "counts"
    p = rec.get("prompts", {})
    if not isinstance(p, dict): return "prompts"
    for pid, d in p.items():
        if not PROMPT_ID.match(pid) or not isinstance(d, dict) or not all(_event_ok(k) and _count(v) for k, v in d.items()): return "prompts"
    ls = rec.get("lessons", {})
    if not isinstance(ls, dict): return "lessons"
    for day, d in ls.items():
        if not str(day).isdigit() or not 1 <= int(day) <= 28 or not isinstance(d, dict): return "lessons"
        if not all(k in LESSON_KEYS and _count(v) for k, v in d.items()): return "lessons"
    if not _count(rec.get("search_no_result", 0)): return "search_no_result"
    return None


def add(dst, src):
    for k, v in src.items():
        dst[k] = dst.get(k, 0) + v


def suppress(d):
    return {k: (v if v >= MIN_CELL else f"<{MIN_CELL}") if isinstance(v, int) else v for k, v in d.items()}


def aggregate(records, allowed_langs):
    by_lang, rejected, feedback = {}, [], []
    for src, rec in records:
        why = validate(rec, allowed_langs)
        if why:
            rejected.append({"file": src, "reason": why}); continue
        L = by_lang.setdefault(rec["lang"], {"reports": 0, "from": None, "to": None, "counts": {}, "prompts": {}, "lessons": {}, "search_no_result": 0, "feedback": 0})
        if rec.get("kind") == "feedback":
            L["feedback"] += 1
            feedback.append({"lang": rec["lang"], "date": rec["date"], "text": mask(rec["text"])}); continue
        L["reports"] += 1
        for k in ("from", "to"):
            v = rec.get(k)
            if v and (L[k] is None or (v < L[k] if k == "from" else v > L[k])): L[k] = v
        add(L["counts"], rec.get("counts", {}))
        for pid, d in rec.get("prompts", {}).items(): add(L["prompts"].setdefault(pid, {}), d)
        for day, d in rec.get("lessons", {}).items(): add(L["lessons"].setdefault(str(int(day)), {}), d)
        L["search_no_result"] += rec.get("search_no_result", 0)
    for L in by_lang.values():
        L["top_copied_prompts"] = [pid for pid, _ in sorted(L["prompts"].items(), key=lambda x: (-x[1].get("copy", 0), x[0]))[:10] if L["prompts"][pid].get("copy", 0) >= MIN_CELL]
        for day, d in L["lessons"].items():
            v = d.get("view_lesson", 0)
            d["done_rate"] = round(d.get("done", 0) / v, 3) if v >= MIN_CELL else None
            d["quiz_rate"] = round(d["quiz_score"] / d["quiz_total"], 3) if d.get("quiz_total", 0) >= MIN_CELL else None
            d.pop("quiz_score", None); d.pop("quiz_total", None)
        L["prompts"] = {k: suppress(v) for k, v in sorted(L["prompts"].items())}
        L["lessons"] = {k: suppress(v) for k, v in sorted(L["lessons"].items(), key=lambda x: int(x[0]))}
    return {"schema": SCHEMA, "min_cell": MIN_CELL, "languages": dict(sorted(by_lang.items())), "feedback": feedback, "rejected": rejected,
            "note": "件数は同意した利用者の端末から届いた分のみ。受信先は未接続（A-011）のため、0件は『利用が無い』ではなく『集計していない』を意味する。"}


def load(inbox):
    out = []
    for f in sorted(Path(inbox).glob("*.json")):
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            out.append((f.name, None)); continue
        for rec in (data if isinstance(data, list) else [data]):
            out.append((f.name, rec))
    return out


def main(argv):
    inbox = Path(argv[1]) if len(argv) > 1 else INBOX
    res = aggregate(load(inbox), langs())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    n = sum(L["reports"] for L in res["languages"].values())
    print(f"usage reports={n} feedback={len(res['feedback'])} rejected={len(res['rejected'])} -> {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
