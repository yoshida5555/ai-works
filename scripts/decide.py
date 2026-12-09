#!/usr/bin/env python3
"""判断の振り分けと記録（operations/DECISION_POLICY.md の手順 2・4）。

  python3 scripts/decide.py check  --flags cost=0,public=0,...      → AUTO / APPROVAL を表示（終了コード 0 / 3）
  python3 scripts/decide.py record --id D-... --title ... --choice ... --reason ... --review ... --flags ...
  python3 scripts/decide.py list                                    → TASKS.json の未決 decision を表示

record は AUTO の判断しか記録しない（APPROVAL なら APPROVALS.json に回すよう指示して終了コード 3）。
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DECISIONS = ROOT / "DECISIONS.md"
LOG = ROOT / "operations" / "decisions.jsonl"
TASKS = ROOT / "TASKS.json"
FLAGS = ("cost", "public", "payment", "third_party", "personal", "expert", "auth", "irreversible")
JST = dt.timezone(dt.timedelta(hours=9))


def parse_flags(s):
    out = {}
    for part in filter(None, (s or "").split(",")):
        k, _, v = part.partition("=")
        k = k.strip()
        if k not in FLAGS:
            raise SystemExit(f"不明なフラグ: {k}（使えるのは {', '.join(FLAGS)}）")
        out[k] = v.strip().lower() in ("1", "true", "yes", "y", "はい")
    missing = [f for f in FLAGS if f not in out]
    if missing:
        raise SystemExit(f"すべてのフラグに答えてください。未回答: {', '.join(missing)}")
    return out


def classify(flags):
    hits = [k for k in FLAGS if flags.get(k)]
    return ("APPROVAL" if hits else "AUTO"), hits


def pending_decisions():
    t = json.loads(TASKS.read_text(encoding="utf-8")) if TASKS.exists() else {"tasks": []}
    items = t.get("tasks", []) if isinstance(t, dict) else t
    return [x for x in items if x.get("category") == "decision" and x.get("status") not in ("done", "cancelled")]


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("--flags", required=True)
    r = sub.add_parser("record")
    for k in ("id", "title", "choice", "reason", "review", "flags"):
        r.add_argument("--" + k, required=True)
    r.add_argument("--options", default="")
    sub.add_parser("list")
    a = ap.parse_args(argv)

    if a.cmd == "list":
        for x in pending_decisions():
            print(f"{x['id']} {x['title']}")
        return 0
    flags = parse_flags(a.flags)
    verdict, hits = classify(flags)
    if a.cmd == "check":
        print(verdict if verdict == "AUTO" else f"APPROVAL（理由: {', '.join(hits)}）→ APPROVALS.json に追加")
        return 0 if verdict == "AUTO" else 3
    if verdict != "AUTO":
        print(f"記録しません：APPROVAL（{', '.join(hits)}）。APPROVALS.json に推奨案付きで追加してください。")
        return 3
    if LOG.exists() and any(json.loads(l).get("id") == a.id for l in LOG.read_text(encoding="utf-8").splitlines() if l.strip()):
        print(f"記録済み: {a.id}")
        return 0
    today = dt.datetime.now(JST).date().isoformat()
    for v in (a.title, a.choice, a.reason, a.review):
        if "|" in v or "\n" in v:
            raise SystemExit("表が崩れるため | と改行は使えません")
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"id": a.id, "date": today, "title": a.title, "options": a.options, "choice": a.choice,
                            "reason": a.reason, "review": a.review, "flags": flags, "verdict": verdict, "by": "AI(auto)"},
                           ensure_ascii=False) + "\n")
    s = DECISIONS.read_text(encoding="utf-8").rstrip("\n")
    s += f"\n| {today} | 【自動判断 {a.id}】{a.title}：{a.choice} | {a.reason} | {a.review} |\n"
    DECISIONS.write_text(s, encoding="utf-8")
    print(f"記録しました: {a.id}（AUTO）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
