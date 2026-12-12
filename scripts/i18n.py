#!/usr/bin/env python3
"""翻訳パイプラインの定型部分。
  status [--lang en] [--fail-on-stale]  マスター更新で古くなった言語版（stale）・未翻訳（missing）を一覧
  stamp --lang en [--ids A,B]           翻訳完了後に元ハッシュを記録
  todo --lang es                        翻訳ジョブ用の作業リスト（AIに渡す）を出力
  qa --lang en                          翻訳品質の自動検査（プレースホルダー・数値・長さ・文字化け）
翻訳そのもの（文章生成）は content ジョブで Claude が行う。逆翻訳による意味確認は qc ジョブで Claude が行い quality-control/backtranslation.py で記録・集計（quality-control/i18n/<lang>/）。
"""
import argparse, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from aiw import content as C

def numbers(s):
    return sorted(re.sub(r"[,\s]", "", n) for n in re.findall(r"\d[\d,]*(?:\.\d+)?", s))

def qa(lang):
    """マスターと言語版の機械的な整合性検査。数値は通貨換算（ja→en は 1/100）を考慮。"""
    issues = []
    lc = C.locales()["locales"].get(lang, {})
    # 金額の換算率（ja→en等は 1/100：架空の金額を現地の桁感にそろえる）と小数点記号（pt-BR・id は「1.210,00」）
    scale = lc.get("amount_scale", {"en": 0.01}.get(lang, 1))
    dec = lc.get("decimal_sep", ".")
    def fmt(v):
        t = f"{v:,.2f}" if scale != 1 else f"{int(v):,}"
        return t.translate(str.maketrans(",.", ".,")) if dec == "," else t
    for rel, iid, m in C.master_units():
        loc = C.load_local(lang, rel, iid)
        if loc is None:
            continue
        r = C.deep_merge(m, loc)
        if "template" in m:
            a, b = set(re.findall(r"\{\{(\w+)\}\}", m["template"])), set(re.findall(r"\{\{(\w+)\}\}", r["template"]))
            if a != b:
                issues.append({"id": iid, "check": "placeholders", "detail": f"{sorted(a)} vs {sorted(b)}"})
            mf = [f["key"] for f in m["form_fields"]]; lf = [f["key"] for f in r["form_fields"]]
            if mf != lf:
                issues.append({"id": iid, "check": "form_keys", "detail": f"{mf} vs {lf}"})
        txt = json.dumps(r, ensure_ascii=False)
        if "�" in txt:
            issues.append({"id": iid, "check": "mojibake"})
        if lang != "ja" and re.search(r"[぀-ヿ]", json.dumps(loc, ensure_ascii=False)):
            issues.append({"id": iid, "check": "untranslated_japanese", "detail": re.findall(r"[^\x00-\x7f]{2,}", json.dumps(loc, ensure_ascii=False))[:5]})
        if "output_example" in m:
            # 金額（4桁以上）がスケール換算後に言語版に存在するか
            for n in re.findall(r"\d{1,3}(?:,\d{3})+", m["output_example"]):
                v = int(n.replace(",", "")) * scale
                cand = fmt(v)
                if cand not in r["output_example"] and not any(x.startswith(f"number_mismatch:{n}") for x in loc.get("_qa_ignore", [])):
                    issues.append({"id": iid, "check": "number_mismatch", "detail": f"{n} -> expected {cand}"})
            # 率（%）は換算しない。小数点記号だけ置き換えて言語版に存在するか
            for n in re.findall(r"\d+\.\d+(?=%)", m["output_example"]):
                cand = n.replace(".", dec)
                if cand not in r["output_example"]:
                    issues.append({"id": iid, "check": "percent_mismatch", "detail": f"{n}% -> expected {cand}%"})
            ratio = len(r["output_example"]) / max(1, len(m["output_example"]))
            if lang != "ja" and not (0.8 <= ratio <= 4.0):
                issues.append({"id": iid, "check": "length_ratio", "detail": round(ratio, 2)})
    return issues

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("--lang"); ap.add_argument("--ids", default="")
    ap.add_argument("--fail-on-stale", action="store_true"); a = ap.parse_args()
    langs = [a.lang] if a.lang else [l for l in C.active_langs() if l != C.locales()["master"]]
    if a.cmd == "status":
        bad = 0
        for l in langs:
            rows = C.i18n_status(l); s = {}
            for r in rows: s[r["status"]] = s.get(r["status"], 0) + 1
            print(l, s); bad += s.get("stale", 0) + s.get("missing", 0)
            for r in rows:
                if r["status"] != "ok": print("  ", r)
        sys.exit(1 if (a.fail_on_stale and bad) else 0)
    if a.cmd == "stamp":
        print(C.stamp(a.lang, set(a.ids.split(",")) if a.ids else None))
    if a.cmd == "todo":
        for r in C.i18n_status(a.lang):
            if r["status"] != "ok": print(json.dumps(r, ensure_ascii=False))
    if a.cmd == "qa":
        iss = qa(a.lang); print(json.dumps(iss, ensure_ascii=False, indent=1)); sys.exit(1 if iss else 0)

if __name__ == "__main__":
    main()
