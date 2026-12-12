"""T-004 追加言語の検証翻訳（es / pt-BR / id、地域依存度lowのプロンプト5本）の自動検査。
販売対象外（locales.json で status=planned）。数値はサンプルデータ（ja）から再計算して照合する。"""
import csv, json, re, sys, unittest
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from aiw import content as C  # noqa: E402
import i18n  # noqa: E402

PILOT_LANGS = ["es", "pt-BR", "id"]
PILOT_IDS = ["ACC-001", "ACC-003", "ACC-008", "ACC-009", "ACC-015"]
REL = "prompts/accounting.json"


def master(iid):
    return next(p for p in C.load_json(C.DATA / REL) if p["id"] == iid)


def pct(a, b):
    return (Decimal(a) / Decimal(b) * 100).quantize(Decimal("0.01"), ROUND_HALF_UP)


class TestPilotTranslations(unittest.TestCase):
    def test_scope_is_low_dependency_and_not_active(self):
        loc = C.locales()
        dep = loc["region_dependent_content"]["prompt_dependency"]
        for iid in PILOT_IDS:
            self.assertEqual(dep[iid], "low", f"{iid} は地域依存度lowのみ対象")
        for lang in PILOT_LANGS:
            self.assertNotEqual(loc["locales"][lang]["status"], "active", f"{lang} は検証段階（販売・公開しない）")
            ids = [p["id"] for p in C.load_json(C.local_path(lang, REL))]
            self.assertEqual(sorted(ids), PILOT_IDS)

    def test_fresh_and_qa_clean(self):
        for lang in PILOT_LANGS:
            for iid in PILOT_IDS:
                _, st = C.resolved(lang, REL, iid, master(iid))
                self.assertEqual(st, "ok", f"{lang} {iid} が stale/missing（再翻訳して i18n.py stamp）")
            self.assertEqual(i18n.qa(lang), [], f"{lang} i18n qa")

    def test_structure_matches_master(self):
        for lang in PILOT_LANGS:
            for iid in PILOT_IDS:
                m = master(iid)
                r, _ = C.resolved(lang, REL, iid, m)
                self.assertEqual(set(re.findall(r"\{\{(\w+)\}\}", r["template"])), {f["key"] for f in m["form_fields"]})
                self.assertEqual([f["key"] for f in r["form_fields"]], [f["key"] for f in m["form_fields"]])
                for mf, rf in zip(m["form_fields"], r["form_fields"]):
                    if "options" in mf:
                        self.assertEqual(len(rf["options"]), len(mf["options"]), f"{lang} {iid} options")
                self.assertEqual(len(r["verification"]), len(m["verification"]), f"{lang} {iid} verification")
                self.assertEqual(len(r["cautions"]), len(m["cautions"]), f"{lang} {iid} cautions")
                # 出力例の表の行数がマスターと同じ（訳抜け・行の追加がない）
                self.assertEqual(r["output_example"].count("\n|"), m["output_example"].count("\n|"), f"{lang} {iid} table rows")
                loc_txt = json.dumps(C.load_local(lang, REL, iid), ensure_ascii=False)
                self.assertIsNone(re.search(r"[぀-ヿ一-鿿]", loc_txt), f"{lang} {iid} に日本語が残っている")
                if "sample-data" in json.dumps(m["input_example"], ensure_ascii=False):
                    self.assertIn(f"sample-data/{lang}/", json.dumps(r["input_example"], ensure_ascii=False))

    def test_kpi_percentages_from_sample_data(self):
        with open(ROOT / "sample-data/ja/monthly_pl_2026.csv", encoding="utf-8-sig") as f:
            rows = {r["月"]: r for r in csv.DictReader(f)}
        sep, oct_ = rows["2026-09"], rows["2026-10"]
        exp = [pct(sep["売上総利益"], sep["売上高"]), pct(oct_["売上総利益"], oct_["売上高"]),
               pct(sep["広告宣伝費"], sep["売上高"]), pct(oct_["広告宣伝費"], oct_["売上高"]),
               pct(sep["販管費合計"], sep["売上高"]), pct(oct_["販管費合計"], oct_["売上高"]),
               pct(sep["営業利益"], sep["売上高"]), pct(oct_["営業利益"], oct_["売上高"]),
               pct(Decimal(oct_["売上高"]) - Decimal(sep["売上高"]), sep["売上高"])]
        for lang in PILOT_LANGS:
            dec = C.locales()["locales"][lang]["decimal_sep"]
            r, _ = C.resolved(lang, REL, "ACC-015", master("ACC-015"))
            for v in exp:
                s = f"{v}".replace(".", dec) + "%"
                self.assertIn(s, r["output_example"], f"{lang} ACC-015 {s}")

    def test_email_amount_and_dates(self):
        # マスター（ja）の金額を 1/100 に換算した値が、各言語の書式で入っているか
        inv = int(re.search(r"(\d{1,3}(?:,\d{3})+)円", master("ACC-008")["output_example"]).group(1).replace(",", ""))
        for lang in PILOT_LANGS:
            dec = C.locales()["locales"][lang]["decimal_sep"]
            amt = f"{Decimal(inv) / 100:,.2f}"
            if dec == ",":
                amt = amt.translate(str.maketrans(",.", ".,"))
            r, _ = C.resolved(lang, REL, "ACC-008", master("ACC-008"))
            self.assertEqual(r["output_example"].count(amt), 2, f"{lang} ACC-008 金額 {amt}")
            self.assertIn(amt, r["input_example"]["facts"])
            for d in ("31", "12"):
                self.assertIn(d, r["output_example"])


if __name__ == "__main__":
    unittest.main()
