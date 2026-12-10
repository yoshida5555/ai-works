#!/usr/bin/env python3
"""翻訳の意味チェック（逆翻訳）とネイティブレビュー用シートの生成（定型処理）。

- 逆翻訳そのもの（en→ja の文章化）は qc ジョブで Claude が行い、quality-control/i18n/<lang>/backtranslation.json に記録する。
  運営側で AI API は呼ばない（CLAUDE.md 6章）。このスクリプトは記録の検査・集計・レポート生成だけを行う。
- 記録には日本語原文と言語版のハッシュを持たせ、どちらかが変わった項目は stale（再チェック待ち）として扱う。
- 逆翻訳は翻訳と同じ AI が行うため独立性が低い。ネイティブ話者レビュー（native-review/）の代わりにはならない。

  report [--lang en]             レポート（quality-control/i18n/<lang>/backtranslation.md）とレビューシート CSV を生成
  record --lang en --file F.json 逆翻訳の記録を追加・更新（F は [{id, field, back, verdict, note}] の配列。ハッシュは自動付与）
"""
import argparse, csv, datetime as dt, hashlib, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from aiw import content as C

VERDICTS = {"match": "意味一致", "adapted": "意図的な現地化", "minor": "軽微な差（要修正）", "mismatch": "意味の食い違い（要修正）"}
# 意味がずれると購入判断・操作に影響する項目を対象にする（全文はネイティブレビューで確認）
TARGET_FIELDS = {"prompts/accounting.json": ["title", "purpose"], "lessons/": ["title", "problem", "deliverable"],
                 "landing.json": ["hero.lead"]}
JST = dt.timezone(dt.timedelta(hours=9))


def _h(s):
    return hashlib.sha256((s or "").encode()).hexdigest()[:12]


def _get(obj, path):
    for k in path.split("."):
        obj = obj.get(k) if isinstance(obj, dict) else None
    return obj


def bt_path(lang):
    return ROOT / "quality-control" / "i18n" / lang / "backtranslation.json"


def load(lang):
    p = bt_path(lang)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"lang": lang, "items": []}


def targets(lang):
    """(id, field, ja_text, local_text) を列挙。言語版が無い項目は除く。"""
    out = []
    for rel, iid, m in C.master_units():
        fields = next((v for k, v in TARGET_FIELDS.items() if rel == k or (k.endswith("/") and rel.startswith(k))), None)
        if not fields:
            continue
        loc = C.load_local(lang, rel, iid)
        if loc is None:
            continue
        r = C.deep_merge(m, loc)
        for f in fields:
            a, b = _get(m, f), _get(r, f)
            if isinstance(a, str) and isinstance(b, str):
                out.append((iid, f, a, b))
    return out


def evaluate(lang):
    data = load(lang)
    rec = {(x["id"], x["field"]): x for x in data["items"]}
    rows, errors = [], []
    for iid, f, ja, loc in targets(lang):
        x = rec.get((iid, f))
        if x is None:
            state = "missing"
        elif x.get("ja_hash") != _h(ja) or x.get("loc_hash") != _h(loc):
            state = "stale"
        else:
            state = "ok"
        if x and x.get("verdict") not in VERDICTS:
            errors.append(f"{iid}.{f}: verdict '{x.get('verdict')}' が不正")
        if x and state == "ok" and x.get("verdict") in ("minor", "mismatch"):
            errors.append(f"{iid}.{f}: {VERDICTS[x['verdict']]}（{x.get('note', '')}）")
        rows.append({"id": iid, "field": f, "ja": ja, "loc": loc, "state": state, "rec": x})
    return rows, errors


def summary_line(lang):
    rows, errors = evaluate(lang)
    n = {s: sum(1 for r in rows if r["state"] == s) for s in ("ok", "stale", "missing")}
    return rows, errors, f"checked {n['ok']}/{len(rows)}; stale={n['stale']}; missing={n['missing']}; needs_fix={len(errors)}"


def review_sheet(lang):
    """ネイティブレビュー用：言語版の全テキストを日本語原文と並べた CSV を生成。"""
    out = []

    def walk(m, r, path, iid, rel):
        if isinstance(r, dict):
            for k, v in r.items():
                if not k.startswith("_"):
                    walk(m.get(k) if isinstance(m, dict) else None, v, f"{path}.{k}" if path else k, iid, rel)
        elif isinstance(r, list):
            for i, v in enumerate(r):
                walk(m[i] if isinstance(m, list) and i < len(m) else None, v, f"{path}[{i}]", iid, rel)
        elif isinstance(r, str) and r.strip() and r != m:
            out.append([rel, iid, path, m if isinstance(m, str) else "", r, "", "", ""])

    for rel, iid, m in C.master_units():
        loc = C.load_local(lang, rel, iid)
        if loc is not None:
            walk(m, loc, "", iid, rel)
    p = ROOT / "quality-control" / "native-review" / f"review_sheet_{lang}.csv"
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["file", "item_id", "path", "japanese_source", lang, "reviewer_verdict(ok/fix)", "suggested_text", "comment"])
        w.writerows(out)
    return p, len(out)


def report(lang):
    rows, errors, line = summary_line(lang)
    sheet, nsheet = review_sheet(lang)
    now = dt.datetime.now(JST).strftime("%Y-%m-%d %H:%M")
    md = [f"# 逆翻訳による意味チェック（{lang}→ja）", "", f"生成：{now} JST（生成物。手で編集しない。記録は backtranslation.json）", "",
          f"- 集計：{line}",
          "- 方法：言語版の重要項目（プロンプトの題名・目的、各Dayの題名・課題・成果物、LPの導入文）を Claude が日本語に訳し戻し、原文と意味を比べた。",
          "- 限界：翻訳と同じ AI による確認のため独立性が低い。自然さ・専門用語の現地での通りやすさは判定できない。ネイティブ話者レビューで確認する。",
          f"- ネイティブレビュー用シート：`quality-control/native-review/{sheet.name}`（{nsheet} 行・全テキスト）", "",
          "| ID | 項目 | 状態 | 判定 | 日本語原文 | 逆翻訳 | メモ |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        x = r["rec"] or {}
        md.append(f"| {r['id']} | {r['field']} | {r['state']} | {VERDICTS.get(x.get('verdict'), '')} | {r['ja']} | {x.get('back', '')} | {x.get('note', '')} |")
    if errors:
        md += ["", "## 要修正"] + [f"- {e}" for e in errors]
    p = bt_path(lang).with_suffix(".md")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(md) + "\n", encoding="utf-8")
    return rows, errors, line


def record(lang, entries):
    data = load(lang)
    cur = {(t[0], t[1]): t for t in targets(lang)}
    idx = {(x["id"], x["field"]): i for i, x in enumerate(data["items"])}
    today = dt.datetime.now(JST).strftime("%Y-%m-%d")
    for e in entries:
        key = (e["id"], e["field"])
        if key not in cur:
            raise SystemExit(f"対象外の項目: {key}")
        if e["verdict"] not in VERDICTS:
            raise SystemExit(f"verdict が不正: {e}")
        _, _, ja, loc = cur[key]
        item = {"id": e["id"], "field": e["field"], "back": e["back"], "verdict": e["verdict"], "note": e.get("note", ""),
                "checked": today, "checked_by": "Claude（qc ジョブ）", "ja_hash": _h(ja), "loc_hash": _h(loc)}
        if key in idx:
            data["items"][idx[key]] = item
        else:
            data["items"].append(item)
    order = {k: i for i, k in enumerate(cur)}
    data["items"].sort(key=lambda x: order.get((x["id"], x["field"]), 1 << 30))
    p = bt_path(lang)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return len(entries)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["report", "record"])
    ap.add_argument("--lang", default="en")
    ap.add_argument("--file")
    a = ap.parse_args()
    if a.cmd == "record":
        print("recorded", record(a.lang, json.loads(Path(a.file).read_text(encoding="utf-8"))))
    rows, errors, line = report(a.lang)
    print(line)
    for e in errors:
        print(" ", e)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
