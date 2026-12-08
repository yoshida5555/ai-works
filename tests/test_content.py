"""コンテンツの自動検査（構造・数値照合・翻訳整合・禁止事項）。python3 -m unittest discover -s tests"""
import csv, json, re, sys, unittest
from decimal import Decimal
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from aiw import content as C  # noqa: E402

REQ_PROMPT = ["id", "job", "task", "difficulty", "purpose", "inputs", "ai", "template", "input_example", "output_example",
              "verification", "cautions", "last_verified", "version", "form_fields", "plan", "free", "verification_status"]
REQ_LESSON = ["title", "problem", "before", "after", "deliverable", "tools", "plan", "steps", "main_prompt", "sample_data",
              "checklist", "mistakes", "advanced_prompts", "videos", "quiz", "expert_review"]
LANGS = C.active_langs()


def fmt(v, lang):
    return f"{Decimal(str(v)):,.2f}" if lang == "en" else f"{int(v):,}"


class TestPrompts(unittest.TestCase):
    def test_fields_and_placeholders(self):
        for lang in LANGS:
            ps = C.bundle(lang)["prompts"]
            self.assertGreaterEqual(len(ps), 10)
            self.assertEqual(len({p["id"] for p in ps}), len(ps))
            for p in ps:
                for k in REQ_PROMPT:
                    self.assertIn(k, p, f"{lang} {p['id']} missing {k}")
                ph = set(re.findall(r"\{\{(\w+)\}\}", p["template"]))
                self.assertEqual(ph, {f["key"] for f in p["form_fields"]}, f"{lang} {p['id']} placeholders != form fields")
                self.assertTrue(set(p["input_example"]) <= ph, f"{lang} {p['id']} input_example keys")
                self.assertIn(p["difficulty"], (1, 2, 3))

    def test_distinct_tasks(self):
        ps = C.bundle("ja")["prompts"]
        self.assertEqual(len({p["title"] for p in ps}), len(ps))


class TestNumbers(unittest.TestCase):
    """出力例の数値を、サンプルデータから再計算した正解値と照合する。"""
    def test_sample_data_recompute(self):
        for lang in LANGS:
            d = ROOT / "sample-data" / lang
            exp = json.loads((d / "expected.json").read_text(encoding="utf-8"))
            rows = list(csv.reader(open(d / "expenses_2026-10.csv", encoding="utf-8-sig")))[1:]
            self.assertEqual(len(rows), exp["expenses"]["count"])
            self.assertEqual(sum(Decimal(r[2]) for r in rows), Decimal(str(exp["expenses"]["total"])))
            bank = list(csv.reader(open(d / "bank_statement_2026-10.csv", encoding="utf-8-sig")))
            book = list(csv.reader(open(d / "cash_ledger_2026-10.csv", encoding="utf-8-sig")))
            self.assertEqual(Decimal(bank[-1][4]), Decimal(str(exp["bank_rec"]["bank_end"])))
            self.assertEqual(Decimal(book[-1][4]), Decimal(str(exp["bank_rec"]["book_end"])))
            adj = Decimal(str(exp["bank_rec"]["book_end"])) + sum(Decimal(str(i["amount"])) * (1 if i["side"] == "bank" else -1) for i in exp["bank_rec"]["items"][:4]) 
            self.assertEqual(adj, Decimal(str(exp["bank_rec"]["adjusted_balance"])))

    def test_output_examples_match_data(self):
        for lang in LANGS:
            exp = json.loads((ROOT / "sample-data" / lang / "expected.json").read_text(encoding="utf-8"))
            P = {p["id"]: p["output_example"] for p in C.bundle(lang)["prompts"]}
            f = lambda v: fmt(v, lang)  # noqa: E731
            self.assertIn(f(exp["expenses"]["total"]), P["ACC-004"])
            self.assertIn(f(exp["expenses"]["total"]), P["ACC-002"])
            if lang == "ja":
                for acc, v in exp["expenses"]["by_account"].items():
                    self.assertIn(f(v), P["ACC-004"], acc)
            for k in ("bank_end", "book_end", "difference", "adjusted_balance"):
                self.assertIn(f(exp["bank_rec"][k]), P["ACC-005"], k)
            for k in ("subtotal", "tax", "total"):
                self.assertIn(f(exp["invoice"][k]), P["ACC-006"], k)
            pl = exp["monthly_pl"]
            for k in ("sales", "cogs", "gross", "ad", "sga", "op"):
                self.assertIn(f(pl["sep"][k]), P["ACC-007"], k)
                self.assertIn(f(pl["oct"][k]), P["ACC-007"], k)
            self.assertIn(f(abs(pl["op_change"])), P["ACC-007"])
            self.assertIn(pl["sales_change_pct"] + "%", P["ACC-007"])
            self.assertIn(pl["gross_margin_sep"] + "%", P["ACC-007"])
            self.assertIn(pl["gross_margin_oct"] + "%", P["ACC-007"])
            self.assertIn(pl["sales_change_pct"] + "%", P["ACC-010"])


class TestLessons(unittest.TestCase):
    def test_lessons_complete(self):
        for lang in LANGS:
            b = C.bundle(lang)
            self.assertEqual(len(b["curriculum"]["days"]), 28)
            pids = {p["id"] for p in b["prompts"]}
            for l in b["lessons"]:
                for k in REQ_LESSON:
                    self.assertTrue(l.get(k), f"{lang} day{l['day']} missing {k}")
                self.assertIn(l["main_prompt"], pids)
                for q in l["quiz"]:
                    self.assertTrue(0 <= q["answer"] < len(q["choices"]))
                for f in l["sample_data"]:
                    self.assertTrue((ROOT / "sample-data" / lang / f).exists(), f)
                self.assertLessEqual(l["minutes"], 15)

    def test_expert_review_flag(self):
        for l in C.bundle("ja")["lessons"]:
            if l["expert_review"]["required"]:
                self.assertNotEqual(l["expert_review"]["status"], "approved_by_ai", "AIレビューだけで承認扱いにしない")


class TestI18n(unittest.TestCase):
    def test_no_stale(self):
        for lang in LANGS:
            if lang == "ja":
                continue
            bad = [r for r in C.i18n_status(lang) if r["status"] != "ok"]
            self.assertEqual(bad, [], f"{lang} stale/missing translations")

    def test_mechanical_qa(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("i18n", ROOT / "scripts" / "i18n.py")
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        for lang in LANGS:
            if lang != "ja":
                self.assertEqual(m.qa(lang), [])


class TestPolicy(unittest.TestCase):
    """禁止事項：経営者個人名の掲載、架空の実績・口コミ。"""
    FORBIDDEN = [r"Kanji\s+Yoshida", r"吉田\s*寛?治?", r"受講者数\s*[\d,]+", r"満足度\s*\d+\s*%", r"\d[\d,]*\s*人が受講", r"students enrolled"]

    def test_no_forbidden_text(self):
        for p in list(ROOT.glob("landing-page/**/*.html")) + list(ROOT.glob("data/**/*.json")) + list(ROOT.glob("marketing/**/*.md")):
            t = p.read_text(encoding="utf-8", errors="ignore")
            for pat in self.FORBIDDEN:
                self.assertIsNone(re.search(pat, t), f"{p}: {pat}")

    def test_lp_sections(self):
        for lang in LANGS:
            t = (ROOT / "landing-page" / lang / "index.html").read_text(encoding="utf-8")
            for sec in ["problems", "value", "before-after", "trial", "curriculum", "howto", "contents", "pricing", "faq", "buy"]:
                self.assertIn(f'id="{sec}"', t, f"{lang} LP missing {sec}")
            for page in ["terms", "privacy", "tokushoho", "refund"]:
                self.assertTrue((ROOT / "landing-page" / lang / f"{page}.html").exists())
            self.assertIn('hreflang="en"', t)


if __name__ == "__main__":
    unittest.main()
