#!/usr/bin/env python3
"""プロンプト実地検証（ChatGPT・Gemini 等の消費者アプリ、無料プラン）の検証票生成と記録集計（定型処理）。

- `build`  : data/ のプロンプト正本から言語別の検証票 quality-control/field-test/checklist_<lang>.md を生成し、
             記録用 CSV（field-test/log.csv）が無ければ見出し行だけで作る。検証票は生成物なので手で編集しない。
- `summary`: log.csv を集計し、プロンプト×AIごとの最新判定を返す（run_qc.py から利用）。

実地検証そのものは人が行う（運営側でAI APIを呼ばない方針。CLAUDE.md 6章）。AIが自分で記録を作ってはいけない。
"""
import csv, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from aiw import content as C

FT = ROOT / "quality-control" / "field-test"
LOG = FT / "log.csv"
COLUMNS = ["date_jst", "tester_role", "prompt_id", "lang", "ai_service", "plan", "model_shown", "input_used",
           "result", "failed_checks", "issue_summary", "minutes", "prompt_version"]
TARGETS = ["ChatGPT", "Gemini"]          # 優先して実地検証する消費者アプリ（無料プラン）
RESULTS = {"pass", "conditional", "fail"}

L = {
    "ja": {"title": "プロンプト実地検証票", "plan": "必要プラン", "check": "検証項目（全てOKなら pass）",
           "common": "共通確認", "id": "ID", "day": "Day", "ver": "版",
           "common_items": ["コピーしたプロンプトがそのまま貼り付けられた（文字化け・欠けなし）",
                            "回答が指定の出力形式（表・見出しなど）になっている",
                            "数値が入力例・出力例と一致する、または再計算で正しい",
                            "分からない点を推測で埋めず『要確認』と書いている",
                            "無料プランの制限（回数・長さ・添付）で止まらなかった（止まった場合は issue_summary に記録）"]},
    "en": {"title": "Prompt field-test checklist", "plan": "Plan needed", "check": "Checks (all OK = pass)",
           "common": "Common checks", "id": "ID", "day": "Day", "ver": "Version",
           "common_items": ["The copied prompt pasted without broken or missing characters",
                            "The answer follows the requested output format (table, headings, etc.)",
                            "Numbers match the input/output example, or are correct when recalculated",
                            "Unclear points are marked as 'to be confirmed' instead of guessed",
                            "Free-plan limits (count, length, attachments) did not block the run (if they did, record it in issue_summary)"]},
}


def build():
    FT.mkdir(parents=True, exist_ok=True)
    for lang in C.active_langs():
        t = L.get(lang, L["en"])
        prompts = sorted(C.bundle(lang)["prompts"], key=lambda p: p["id"])
        md = [f"# {t['title']}（{lang}）", "",
              "<!-- 生成物：python3 quality-control/field_test.py build で再生成。手で編集しない -->", "",
              f"## {t['common']}"] + [f"- [ ] {x}" for x in t["common_items"]] + [""]
        for p in prompts:
            md += [f"## {p['id']} {p['title']}", f"- {t['day']}: {p.get('day')} / {t['ver']}: {p.get('version')} / {t['plan']}: {p.get('plan')}", "",
                   f"**{t['check']}**"] + [f"- [ ] {v}" for v in p.get("verification", [])] + [""]
        (FT / f"checklist_{lang}.md").write_text("\n".join(md), encoding="utf-8")
    if not LOG.exists():
        with open(LOG, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(COLUMNS)
    print(f"field-test: checklists for {C.active_langs()} / log={LOG.relative_to(ROOT)}")


def read_log():
    if not LOG.exists():
        return [], []
    rows, errors = [], []
    with open(LOG, encoding="utf-8") as f:
        r = csv.DictReader(f)
        if r.fieldnames != COLUMNS:
            return [], [f"log.csv の列が様式と違います: {r.fieldnames}"]
        for i, row in enumerate(r, start=2):
            if row["result"] not in RESULTS:
                errors.append(f"{i}行目: result は pass/conditional/fail のいずれか（{row['result']!r}）")
                continue
            rows.append(row)
    return rows, errors


def summary():
    """{(lang, prompt_id, ai): latest_result}、全プロンプト数、エラー一覧。"""
    rows, errors = read_log()
    latest = {}
    for row in sorted(rows, key=lambda r: r["date_jst"]):
        latest[(row["lang"], row["prompt_id"], row["ai_service"])] = row["result"]
    total = {lang: [p["id"] for p in C.bundle(lang)["prompts"]] for lang in C.active_langs()}
    return latest, total, errors


def report_lines():
    latest, total, errors = summary()
    out = []
    for lang, ids in total.items():
        for ai in TARGETS:
            done = [i for i in ids if (lang, i, ai) in latest]
            passed = [i for i in done if latest[(lang, i, ai)] == "pass"]
            out.append(f"[{lang}] {ai} 無料プランでの実地検証：{len(done)}/{len(ids)} 本実施・合格 {len(passed)} 本"
                       + ("（未実施。手順：quality-control/field-test/README.md）" if not done else ""))
    return out, errors


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "build"
    if cmd == "build":
        build()
    elif cmd == "summary":
        lines, errs = report_lines()
        print("\n".join(lines + errs))
        sys.exit(1 if errs else 0)
    else:
        sys.exit(f"unknown command: {cmd}")
