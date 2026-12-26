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


class TestDay4to16Prompts(unittest.TestCase):
    """ACC-011〜015 の出力例を、サンプルデータ（契約書・経費・銀行明細・請求書・月次損益）から再計算した値と照合する。"""
    def setUp(self):
        self.d = {}
        for lang in LANGS:
            exp = json.loads((ROOT / "sample-data" / lang / "expected.json").read_text(encoding="utf-8"))
            P = {p["id"]: p for p in C.bundle(lang)["prompts"]}
            self.d[lang] = (exp, P, lambda v, lang=lang: fmt(v, lang))

    def test_contract_terms_in_source_and_output(self):
        for lang, (exp, P, f) in self.d.items():
            src = (ROOT / "sample-data" / lang / "service_agreement_shirasagi.txt").read_text(encoding="utf-8")
            out = P["ACC-011"]["output_example"]
            ct = exp["contract"]
            for v in (ct["fee_monthly"], ct["overtime_rate"]):
                self.assertIn(f(v), src); self.assertIn(f(v), out)
            self.assertEqual(Decimal(str(ct["liability_cap_at_current_fee"])), Decimal(str(ct["fee_monthly"])) * ct["liability_months"])
            self.assertIn(f(ct["liability_cap_at_current_fee"]), out)
            self.assertIn(ct["late_interest_pct"] + "%", src); self.assertIn(ct["late_interest_pct"] + "%", out)
            for n in (ct["included_hours"], ct["termination_notice_days"], ct["liability_months"], ct["confidentiality_years"], ct["renewal_notice_months"]):
                self.assertRegex(src, rf"(?<!\d){n}(?!\d)")
            # 更新を止める期限 = 契約終了日の renewal_notice_months か月前の月末
            from datetime import date
            end = date.fromisoformat(ct["end"]); m = end.month - ct["renewal_notice_months"]
            y, m = (end.year, m) if m > 0 else (end.year - 1, m + 12)
            import calendar
            dl = date(y, m, min(end.day, calendar.monthrange(y, m)[1]))
            self.assertEqual(dl.isoformat(), ct["renewal_deadline"])
            want = f"{dl.year}年{dl.month}月{dl.day}日" if lang == "ja" else f"{calendar.month_name[dl.month]} {dl.day}, {dl.year}"
            self.assertIn(want, out)
            self.assertIn("service_agreement_shirasagi.txt", P["ACC-011"]["input_example"]["contract"])

    def test_excel_formulas_expected_values(self):
        for lang, (exp, P, f) in self.d.items():
            rows = list(csv.reader(open(ROOT / "sample-data" / lang / "expenses_2026-10_answer.csv", encoding="utf-8-sig")))[1:]
            out = P["ACC-012"]["output_example"]
            travel = "旅費交通費" if lang == "ja" else "Travel"
            self.assertIn(f(sum(Decimal(r[2]) for r in rows)), out)
            self.assertIn(f(sum(Decimal(r[2]) for r in rows if r[3] == travel)), out)
            self.assertIn(f'"{travel}"', out)
            th = Decimal(10000) if lang == "ja" else Decimal(100)
            n_big = sum(1 for r in rows if Decimal(r[2]) >= th)
            self.assertRegex(out, rf"\| {n_big} \|")
            self.assertRegex(out, rf"\| {len(rows)} \|")
            self.assertIn("=SUM(C2:C21)", out); self.assertEqual(len(rows), 20)

    def test_bank_cleanup_totals(self):
        for lang, (exp, P, f) in self.d.items():
            out = P["ACC-013"]["output_example"]
            bank = list(csv.reader(open(ROOT / "sample-data" / lang / "bank_statement_2026-10.csv", encoding="utf-8-sig")))[1:]
            body = bank[1:]
            dep = sum(Decimal(r[2]) for r in body); wd = sum(Decimal(r[3]) for r in body)
            self.assertEqual(Decimal(bank[0][4]) + dep - wd, Decimal(bank[-1][4]))
            for v in (bank[0][4], dep, wd, bank[-1][4]):
                self.assertIn(f(v), out)
            for r in body:
                amt = r[2] if Decimal(r[2]) else r[3]
                self.assertIn(f"| {f(amt)} |", out, r[1])
            self.assertEqual(out.count("\n| 2026-10-"), len(body))

    def test_journal_entry_balances(self):
        for lang, (exp, P, f) in self.d.items():
            out = P["ACC-014"]["output_example"]
            inv = exp["invoice"]
            for k in ("tax", "total"):
                self.assertIn(f(inv[k]), out)
            lines = [Decimal(str(v)) * (Decimal(1) if lang == "ja" else Decimal("0.01")) for v in (80000, 30000)]
            self.assertEqual(sum(lines), Decimal(str(inv["subtotal"])))
            for v in lines:
                self.assertIn(f(v), out)

    def test_kpi_values(self):
        for lang, (exp, P, f) in self.d.items():
            out = P["ACC-015"]["output_example"]
            for mon in ("sep", "oct"):
                for k, v in exp["kpi"][mon].items():
                    self.assertIn(v + "%", out, f"{lang} {mon} {k}")
            self.assertIn(exp["monthly_pl"]["sales_change_pct"] + "%", out)
            rows = list(csv.reader(open(ROOT / "sample-data" / lang / "monthly_pl_2026.csv", encoding="utf-8-sig")))
            self.assertTrue(rows[6][0].endswith("09") and rows[7][0].endswith("10"), "Excel行番号（9月=7行目・10月=8行目）")

    def test_lesson_day4(self):
        for lang in LANGS:
            l = next(x for x in C.bundle(lang)["lessons"] if x["day"] == 4)
            self.assertEqual(l["main_prompt"], "ACC-011")
            exp = json.loads((ROOT / "sample-data" / lang / "expected.json").read_text(encoding="utf-8"))
            txt = json.dumps(l["checklist"], ensure_ascii=False)
            self.assertIn(fmt(exp["contract"]["fee_monthly"], lang), txt)
            self.assertIn(fmt(exp["contract"]["overtime_rate"], lang), txt)
            self.assertEqual(l["expert_review"]["status"], "pending")


class TestDay5AndAcc016to020(unittest.TestCase):
    """Day 5 教材と ACC-016〜020 の出力例を、サンプルデータ（経費・月次損益・銀行明細・資金繰り予定）から再計算した値と照合する。"""
    def setUp(self):
        self.d = {}
        for lang in LANGS:
            d = ROOT / "sample-data" / lang
            exp = json.loads((d / "expected.json").read_text(encoding="utf-8"))
            P = {p["id"]: p for p in C.bundle(lang)["prompts"]}
            pl = [[r[0]] + [Decimal(x) for x in r[1:]] for r in list(csv.reader(open(d / "monthly_pl_2026.csv", encoding="utf-8-sig")))[1:]]
            self.d[lang] = (d, exp, P, pl, lambda v, lang=lang: fmt(v, lang))

    @staticmethod
    def q2(x):
        return str(x.quantize(Decimal("0.01"), rounding="ROUND_HALF_UP"))

    def test_lesson_day5(self):
        for lang, (d, exp, P, pl, f) in self.d.items():
            l = next(x for x in C.bundle(lang)["lessons"] if x["day"] == 5)
            self.assertEqual(l["main_prompt"], "ACC-012")
            rows = list(csv.reader(open(d / "expenses_2026-10_answer.csv", encoding="utf-8-sig")))[1:]
            travel = "旅費交通費" if lang == "ja" else "Travel"
            txt = json.dumps(l["checklist"], ensure_ascii=False)
            self.assertIn(f(sum(Decimal(r[2]) for r in rows)), txt)
            self.assertIn(f(sum(Decimal(r[2]) for r in rows if r[3] == travel)), txt)
            self.assertIn(str(len(rows)), txt)
            th = Decimal(10000) if lang == "ja" else Decimal(100)
            self.assertIn(f"{sum(1 for r in rows if Decimal(r[2]) >= th)}", txt)
            self.assertIn("21", txt)  # 最終行
            self.assertIn("expenses_2026-10_answer.csv", l["sample_data"])

    def test_anomaly(self):
        for lang, (d, exp, P, pl, f) in self.d.items():
            out = P["ACC-016"]["output_example"]
            base, octo = pl[:6], pl[6]
            flagged = []
            for j in range(1, 10):
                avg = sum(r[j] for r in base) / 6
                avg_disp = avg.quantize(Decimal(1) if lang == "ja" else Decimal("0.01"), rounding="ROUND_HALF_UP")
                dev = self.q2((octo[j] / avg - 1) * 100)
                self.assertIn(f"| {f(avg_disp)} | {f(octo[j])} |", out, f"{lang} col{j}")
                self.assertIn(dev.lstrip("-") + "%", out)
                if abs(Decimal(dev)) >= 20:
                    flagged.append(j)
            self.assertEqual(flagged, [6, 9])  # 広告宣伝費・営業利益
            self.assertEqual(out.count("★" if lang == "ja" else "| * |"), 3)  # 2項目＋原価率
            rates = {self.q2(r[2] / r[1] * 100) for r in base}
            self.assertEqual(rates, {"60.00"})
            self.assertIn(self.q2(octo[2] / octo[1] * 100) + "%", out)
            self.assertIn("=AVERAGE(G2:G7)", out)

    def test_cash_plan(self):
        for lang, (d, exp, P, pl, f) in self.d.items():
            out = P["ACC-017"]["output_example"]
            rows = list(csv.reader(open(d / "cash_plan_inputs_2026-11.csv", encoding="utf-8-sig")))[1:]
            bank = list(csv.reader(open(d / "bank_statement_2026-10.csv", encoding="utf-8-sig")))
            opening = Decimal(rows[0][2])
            self.assertEqual(opening, Decimal(bank[-1][4]), "期首は銀行明細の10月末残高")
            mn = Decimal(10000) if lang == "en" else Decimal(1000000)
            bal = opening; short = []
            for i in range(3):
                inn = sum(Decimal(r[2 + i]) for r in rows if r[0] in ("入金", "In"))
                outt = sum(Decimal(r[2 + i]) for r in rows if r[0] in ("出金", "Out"))
                start, bal = bal, bal + inn - outt
                self.assertIn(f"| {f(start)} | {f(inn)} | {f(outt)} |", out)
                self.assertIn(f"| {f(bal)} |", out)
                if bal < mn:
                    short.append(i); self.assertIn(f(mn - bal), out)
            self.assertEqual(short, [1, 2])
            self.assertIn(f(mn), P["ACC-017"]["input_example"]["min_balance"])

    def test_power_query_checks(self):
        for lang, (d, exp, P, pl, f) in self.d.items():
            out = P["ACC-018"]["output_example"]
            bank = list(csv.reader(open(d / "bank_statement_2026-10.csv", encoding="utf-8-sig")))
            body = bank[2:]
            self.assertRegex(out, rf"\| {len(body)} \|")
            self.assertIn(f(sum(Decimal(r[2]) for r in body)), out)
            self.assertIn(f(sum(Decimal(r[3]) for r in body)), out)
            self.assertIn(f(bank[1][4]), out); self.assertIn(f(bank[-1][4]), out)
            self.assertIn(bank[1][1], out)  # 前月繰越の摘要の表記

    def test_dashboard(self):
        for lang, (d, exp, P, pl, f) in self.d.items():
            out = P["ACC-019"]["output_example"]
            ys = sum(r[1] for r in pl); yo = sum(r[9] for r in pl)
            for v in (pl[6][1], pl[6][9], ys, yo):
                self.assertIn(f(v), out)
            self.assertIn(self.q2(pl[6][9] / pl[6][1] * 100) + "%", out)
            self.assertIn(self.q2(yo / ys * 100) + "%", out)
            self.assertIn(self.q2((pl[6][1] / pl[5][1] - 1) * 100) + "%", out)
            self.assertIn("=SUM(B2:B8)", out); self.assertEqual(len(pl), 7)

    def test_budget(self):
        for lang, (d, exp, P, pl, f) in self.d.items():
            out = P["ACC-020"]["output_example"]
            inp = P["ACC-020"]["input_example"]["assumptions"]
            sc = Decimal(1) if lang == "ja" else Decimal("0.01")
            sales = [Decimal(v) * sc for v in (9000000, 9600000, 8400000)]
            people, rent, other = (Decimal(v) * sc for v in (1900000, 330000, 560000))
            for v in sales + [people, rent, other]:
                self.assertIn(f(v), inp)
            ops = []
            for s_ in sales:
                cg = s_ * Decimal("0.6"); ad = s_ * Decimal("0.03"); sga = people + rent + ad + other
                ops.append(s_ - cg - sga)
                for v in (cg, s_ - cg, ad, sga, s_ - cg - sga):
                    self.assertIn(f(v), out)
            self.assertIn(f(sum(ops)), out)
            self.assertIn(f(sum(ops) - sum(sales) * Decimal("0.03")), out)  # 原価率63%の試算
            self.assertIn(exp["kpi"]["oct"]["ad_ratio"] + "%", out)
            self.assertIn("=B4-B9", out)


class TestDay6(unittest.TestCase):
    """Day 6 教材（銀行明細の表記ゆれ整形）のチェックリストの数値を、サンプルの銀行明細から再計算した値と照合する。"""
    def test_lesson_day6(self):
        for lang in LANGS:
            l = next(x for x in C.bundle(lang)["lessons"] if x["day"] == 6)
            self.assertEqual(l["main_prompt"], "ACC-013")
            self.assertIn("bank_statement_2026-10.csv", l["sample_data"])
            bank = list(csv.reader(open(ROOT / "sample-data" / lang / "bank_statement_2026-10.csv", encoding="utf-8-sig")))[1:]
            body = bank[1:]
            dep = sum(Decimal(r[2]) for r in body); wd = sum(Decimal(r[3]) for r in body)
            opening, closing = Decimal(bank[0][4]), Decimal(bank[-1][4])
            self.assertEqual(opening + dep - wd, closing)
            txt = json.dumps(l["checklist"], ensure_ascii=False)
            for v in (opening, dep, wd, closing):
                self.assertIn(fmt(v, lang), txt)
            self.assertIn(str(len(body)), txt)
            steps = json.dumps(l["steps"], ensure_ascii=False)
            self.assertIn(str(len(body)), steps)  # 「取引は8行」
            self.assertFalse(l["expert_review"]["required"])
            # 10/28 の候補が2社ある（ACC-013 の入力例と一致）
            P = {p["id"]: p for p in C.bundle(lang)["prompts"]}
            self.assertEqual(len(P["ACC-013"]["input_example"]["partners"].split("\n")), 5)
            self.assertIn("10-28" if lang == "en" else "10/28", P["ACC-013"]["output_example"])


class TestDay7(unittest.TestCase):
    """Day 7 教材（AI出力の検証）のチェックリストの数値を、サンプルの月次損益（9月・10月）から再計算した値と照合する。"""
    def test_lesson_day7(self):
        for lang in LANGS:
            l = next(x for x in C.bundle(lang)["lessons"] if x["day"] == 7)
            self.assertEqual(l["main_prompt"], "ACC-010")
            self.assertIn("monthly_pl_2026.csv", l["sample_data"])
            rows = list(csv.reader(open(ROOT / "sample-data" / lang / "monthly_pl_2026.csv", encoding="utf-8-sig")))
            head = rows[0]
            sep = dict(zip(head, rows[6])); octo = dict(zip(head, rows[7]))
            self.assertTrue(sep[head[0]].endswith("09") and octo[head[0]].endswith("10"))
            col = lambda r, i: Decimal(r[head[i]])
            sales_s, sales_o = col(sep, 1), col(octo, 1)
            op_s, op_o = col(sep, 9), col(octo, 9)
            pay_s, pay_o = col(sep, 4), col(octo, 4)
            ad_s, ad_o = col(sep, 6), col(octo, 6)
            txt = json.dumps(l["checklist"], ensure_ascii=False)
            pct = ((sales_o - sales_s) / sales_s * 100).quantize(Decimal("0.01"))
            self.assertEqual(str(pct), "6.25")
            self.assertIn("6.25%", txt)
            for v in (sales_s, sales_o, op_s, op_o, op_s - op_o, pay_s, ad_s, ad_o, ad_o - ad_s):
                self.assertIn(fmt(v, lang), txt, f"{lang} {v}")
            self.assertEqual(pay_s, pay_o, "人件費は9月・10月で同額（「人件費が原因」は誤り）")
            self.assertGreater(col(octo, 2), col(sep, 2), "売上原価は増加")
            # 営業利益の減少 = 売上総利益の減少 + 販管費の増加
            self.assertEqual(op_s - op_o, (col(sep, 3) - col(octo, 3)) + (col(octo, 8) - col(sep, 8)))
            # ACC-010 の入力例（検証対象のAI回答）と同じ数値を扱う
            P = {p["id"]: p for p in C.bundle(lang)["prompts"]}
            ex = P["ACC-010"]["input_example"]
            self.assertIn("7.2%", ex["output"])
            self.assertIn(fmt(sales_o, lang) if lang == "en" else "935万円", ex["output"])
            self.assertTrue(l["expert_review"]["required"])
            self.assertEqual(l["expert_review"]["status"], "pending")


class TestDay8(unittest.TestCase):
    """Day 8 教材（請求書からの項目抽出）のチェックリストの数値を、サンプルの請求書から再計算した値と照合する。"""
    def test_lesson_day8(self):
        num = lambda t: Decimal(t.replace(",", ""))  # noqa: E731
        for lang in LANGS:
            l = next(x for x in C.bundle(lang)["lessons"] if x["day"] == 8)
            self.assertEqual(l["main_prompt"], "ACC-006")
            self.assertIn("invoice_kawasemi_2026-10.txt", l["sample_data"])
            text = (ROOT / "sample-data" / lang / "invoice_kawasemi_2026-10.txt").read_text(encoding="utf-8")
            exp = json.loads((ROOT / "sample-data" / lang / "expected.json").read_text(encoding="utf-8"))["invoice"]
            items = re.findall(r"^\S.*?\s+(\d+)\s+([\d,]+(?:\.\d+)?)\s+([\d,]+(?:\.\d+)?)\s*$", text, re.M)
            self.assertEqual(len(items), 2, "明細は2行")
            for q, u, a in items:
                self.assertEqual(int(q) * num(u), num(a), "数量×単価＝金額")
            sub = sum(num(a) for _, _, a in items)
            self.assertEqual(sub, Decimal(str(exp["subtotal"])))
            self.assertEqual(sub + Decimal(str(exp["tax"])), Decimal(str(exp["total"])))
            txt = json.dumps(l["checklist"], ensure_ascii=False)
            for v in (exp["subtotal"], exp["tax"], exp["total"]):
                self.assertIn(fmt(v, lang), txt, f"{lang} {v}")
            for _, u, a in items:
                self.assertIn(fmt(num(a), lang), txt)
            multi = [(q, u) for q, u, _ in items if int(q) > 1]
            self.assertTrue(multi and all(fmt(num(u), lang) in txt for _, u in multi), "数量2以上の行の単価")
            self.assertIn(exp["number"], txt)
            self.assertIn(exp["number"], json.dumps(l["steps"], ensure_ascii=False))
            due = "November 30, 2026" if lang == "en" else "2026年11月30日"
            self.assertEqual(exp["due"], "2026-11-30")
            self.assertIn(due, txt)
            # ACC-006 の出力例（教材で使うプロンプト）と同じ数値・計算チェックを扱う
            P = {p["id"]: p for p in C.bundle(lang)["prompts"]}
            out = P["ACC-006"]["output_example"]
            for v in (exp["subtotal"], exp["tax"], exp["total"]):
                self.assertIn(fmt(v, lang), out)
            self.assertIn(due, out)
            self.assertFalse(l["expert_review"]["required"])


class TestDay9(unittest.TestCase):
    """Day 9 教材（仕訳案）のチェックリストの数値を、サンプルの請求書から再計算した仕訳（税抜経理）と照合する。"""
    def test_lesson_day9(self):
        num = lambda t: Decimal(t.replace(",", ""))  # noqa: E731
        for lang in LANGS:
            l = next(x for x in C.bundle(lang)["lessons"] if x["day"] == 9)
            self.assertEqual(l["main_prompt"], "ACC-014")
            self.assertIn("invoice_kawasemi_2026-10.txt", l["sample_data"])
            text = (ROOT / "sample-data" / lang / "invoice_kawasemi_2026-10.txt").read_text(encoding="utf-8")
            exp = json.loads((ROOT / "sample-data" / lang / "expected.json").read_text(encoding="utf-8"))["invoice"]
            items = re.findall(r"^\S.*?\s+(\d+)\s+([\d,]+(?:\.\d+)?)\s+([\d,]+(?:\.\d+)?)\s*$", text, re.M)
            self.assertEqual(len(items), 2, "明細は2行")
            lines = [num(a) for _, _, a in items]
            tax, total = Decimal(str(exp["tax"])), Decimal(str(exp["total"]))
            debit = sum(lines) + tax  # 税抜経理：明細ごとの費用＋仮払消費税等
            self.assertEqual(debit, total, "借方合計＝請求書の合計")
            txt = json.dumps(l["checklist"], ensure_ascii=False)
            for v in lines + [tax, total]:
                self.assertIn(fmt(v, lang), txt, f"{lang} {v}")
            self.assertIn(exp["number"], json.dumps(l["steps"], ensure_ascii=False))
            # ACC-014 の出力例と同じ仕訳・検算の数値
            out = {p["id"]: p for p in C.bundle(lang)["prompts"]}["ACC-014"]["output_example"]
            for v in lines + [tax, total]:
                self.assertIn(fmt(v, lang), out)
            m = re.findall(r"\|\s*2026-10-31\s*\|[^|]*\|\s*([\d,.]+)\s*\|", out)
            self.assertEqual(sum(num(x) for x in m), total, "出力例の借方合計")
            self.assertTrue(l["expert_review"]["required"])
            self.assertEqual(l["expert_review"]["status"], "pending")


class TestDay10(unittest.TestCase):
    """Day 10 教材（銀行残高照合）のチェックリストの数値を、銀行明細と帳簿のCSVから再計算した値と照合する。"""
    def test_lesson_day10(self):
        for lang in LANGS:
            l = next(x for x in C.bundle(lang)["lessons"] if x["day"] == 10)
            self.assertEqual(l["main_prompt"], "ACC-005")
            d = ROOT / "sample-data" / lang
            for f in ("bank_statement_2026-10.csv", "cash_ledger_2026-10.csv"):
                self.assertIn(f, l["sample_data"])
            rd = lambda f: list(csv.reader(open(d / f, encoding="utf-8-sig")))[1:]  # noqa: E731
            bank, book = rd("bank_statement_2026-10.csv"), rd("cash_ledger_2026-10.csv")
            # 各行の残高が 前行残高＋入金−出金 で続いている
            for rows in (bank, book):
                for a, b in zip(rows, rows[1:]):
                    self.assertEqual(Decimal(a[4]) + Decimal(b[2]) - Decimal(b[3]), Decimal(b[4]))
            signed = lambda rows: [Decimal(r[2]) - Decimal(r[3]) for r in rows[1:]]  # noqa: E731
            bs, ks = signed(bank), signed(book)
            bank_only = [v for v in bs if v not in ks]
            book_only = [v for v in ks if v not in bs]
            # 転記誤り＝同じ符号で桁が入れ替わった入金（差額は9の倍数）
            pairs = [(b, k) for b in bank_only for k in book_only if b > 0 and k > 0 and sorted(str(b)) == sorted(str(k))]
            self.assertEqual(len(pairs), 1)
            (b_ok, k_bad), = pairs
            self.assertEqual((k_bad - b_ok) % 9, 0)
            missing = [v for v in bank_only if v != b_ok]       # 帳簿未記帳（帳簿修正）
            timing = [v for v in book_only if v != k_bad]      # 銀行未処理（時期のずれ）
            bank_end, book_end = Decimal(bank[-1][4]), Decimal(book[-1][4])
            adj_book = book_end + sum(missing) + (b_ok - k_bad)
            adj_bank = bank_end + sum(timing)
            self.assertEqual(adj_book, adj_bank, "調整後残高が一致")
            exp = json.loads((d / "expected.json").read_text(encoding="utf-8"))["bank_rec"]
            self.assertEqual(adj_book, Decimal(str(exp["adjusted_balance"])))
            txt = json.dumps(l["checklist"], ensure_ascii=False)
            for v in [bank_end, book_end, bank_end - book_end, adj_book, k_bad - b_ok] + [abs(x) for x in missing + timing]:
                self.assertIn(fmt(v, lang), txt, f"{lang} {v}")
            steps = json.dumps(l["steps"], ensure_ascii=False)
            self.assertIn(fmt(bank_end, lang), steps)
            self.assertIn(fmt(book_end, lang), steps)
            # ACC-005 の出力例も同じ調整後残高
            out = {p["id"]: p for p in C.bundle(lang)["prompts"]}["ACC-005"]["output_example"]
            self.assertIn(fmt(adj_book, lang), out)
            self.assertTrue(l["expert_review"]["required"])
            self.assertEqual(l["expert_review"]["status"], "pending")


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

    def test_checklist_fits_video(self):
        # 解説動画のチェックリスト画面（自動縮小の下限70%）に収まる長さ。実績：英語版 Day 5 の391文字は合格、Day 8 の454文字は text_overflow（T-024）
        for lang in LANGS:
            for l in C.bundle(lang)["lessons"]:
                self.assertLessEqual(sum(len(c) for c in l["checklist"]), 400, f"{lang} day{l['day']}")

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


class TestSamplesInfo(unittest.TestCase):
    def test_every_sample_file_described(self):  # T-034 ファイルを増やしたら説明（日英）も必ず書く
        for lang, p in (("ja", ROOT / "data" / "samples.json"), ("en", ROOT / "data" / "i18n" / "en" / "samples.json")):
            info = json.loads(p.read_text(encoding="utf-8"))["files"]
            files = {f.name for f in (ROOT / "sample-data" / lang).iterdir() if f.suffix in (".csv", ".txt")}
            self.assertEqual(set(info), files, lang)
            for n, v in info.items():
                self.assertTrue(v["title"].strip() and v["note"].strip(), f"{lang} {n}")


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


class TestDay11(unittest.TestCase):
    """Day 11 教材（経費分類）のチェックリストの数値を、経費一覧と模範解答のCSVから再計算した値と照合する。"""
    def test_lesson_day11(self):
        for lang in LANGS:
            l = next(x for x in C.bundle(lang)["lessons"] if x["day"] == 11)
            self.assertEqual(l["main_prompt"], "ACC-004")
            self.assertIn("expenses_2026-10.csv", l["sample_data"])
            d = ROOT / "sample-data" / lang
            raw = list(csv.reader(open(d / "expenses_2026-10.csv", encoding="utf-8-sig")))[1:]
            ans = list(csv.reader(open(d / "expenses_2026-10_answer.csv", encoding="utf-8-sig")))[1:]
            self.assertEqual([r[:3] for r in ans], raw)  # 模範解答は元データの金額を変えていない
            total = sum(Decimal(r[2]) for r in raw)
            by = {}
            for r in ans:
                by[r[3]] = by.get(r[3], Decimal(0)) + Decimal(r[2])
            self.assertEqual(sum(by.values()), total)
            exp = json.loads((d / "expected.json").read_text(encoding="utf-8"))["expenses"]
            self.assertEqual(len(raw), exp["count"])
            self.assertEqual(total, Decimal(str(exp["total"])))
            for k, v in exp["by_account"].items():
                self.assertEqual(by[k], Decimal(str(v)), f"{lang} {k}")
            meet, ent = ("会議費", "交際費") if lang == "ja" else ("Meeting expenses", "Client entertainment")
            review = [k for k in by if k.startswith("要確認") or k.startswith("Needs review")]
            self.assertEqual(len(review), 1)
            # 要確認の金額基準は ACC-004 の入力例と同じ
            P = {p["id"]: p for p in C.bundle(lang)["prompts"]}["ACC-004"]
            th = Decimal(P["input_example"]["threshold"])
            self.assertEqual([Decimal(r[2]) for r in raw if Decimal(r[2]) >= th], [by[review[0]]])
            txt = json.dumps(l["checklist"], ensure_ascii=False)
            self.assertIn(str(len(raw)), txt)
            for v in (total, by[review[0]], by[meet], by[ent]):
                self.assertIn(fmt(v, lang), txt, f"{lang} {v}")
            self.assertEqual(txt.count(fmt(total, lang)), 2)  # 合計と科目別合計の総和
            steps = json.dumps(l["steps"], ensure_ascii=False)
            self.assertIn(fmt(total, lang), steps)
            self.assertIn(P["input_example"]["threshold"], steps)
            # ACC-004 の出力例も同じ合計・要確認金額
            self.assertIn(fmt(total, lang), P["output_example"])
            self.assertIn(fmt(by[review[0]], lang), P["output_example"])
            self.assertTrue(l["expert_review"]["required"])
            self.assertEqual(l["expert_review"]["status"], "pending")


class TestPlaceholderGuide(unittest.TestCase):
    """手順の説明にある【ここに…】／[PASTE HERE] が、コピー用プロンプトの実際の表示と同じか（違うと初心者が置き換え場所を見つけられない）。"""
    LABEL = {"ja": "【ここに入力】", "en": "[PASTE HERE]"}

    def test_guide_matches_prompt_label(self):
        src = {f: (ROOT / f).read_text(encoding="utf-8") for f in ("scripts/build_content.py", "web-app/assets/app.js")}
        for lang, label in self.LABEL.items():
            for f, t in src.items():
                self.assertIn(label, t, f"{f}: {lang}")
            b = C.bundle(lang)
            guide = json.dumps([b["common_steps"], [l["steps"] for l in b["lessons"].values()] if isinstance(b["lessons"], dict)
                                else [l["steps"] for l in b["lessons"]]], ensure_ascii=False)
            found = set(re.findall(r"【ここに[^】]*】" if lang == "ja" else r"\[PASTE[^\]]*\]", guide))
            self.assertEqual(found, {label}, lang)


if __name__ == "__main__":
    unittest.main()


class TestDay12(unittest.TestCase):
    """Day 12 教材（ビジネスメール）の3通の事実（金額・日付・曜日・請求書番号）を、サンプルデータと ACC-008 の入力例と照合する。"""
    def test_lesson_day12(self):
        import datetime
        WD = {"ja": "月火水木金土日", "en": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]}
        for lang in LANGS:
            b = C.bundle(lang)
            l = next(x for x in b["lessons"] if x["day"] == 12)
            self.assertEqual(l["main_prompt"], "ACC-008")
            self.assertFalse(l["expert_review"]["required"])
            for f in ("invoice_kawasemi_2026-10.txt", "expenses_2026-10.csv"):
                self.assertIn(f, l["sample_data"])
            d = ROOT / "sample-data" / lang
            steps = json.dumps(l["steps"], ensure_ascii=False)
            chk = json.dumps(l["checklist"], ensure_ascii=False)
            P = {p["id"]: p for p in b["prompts"]}["ACC-008"]
            ex = P["input_example"]
            # 1通目：ACC-008 の入力例そのもの。期限の曜日がカレンダーと合い、出力例に同じ金額・期限が入る
            self.assertIn(ex["facts"], steps)
            self.assertIn(ex["deadline"], steps)
            self.assertIn(ex["deadline"], chk)
            amt1 = re.search(r"[\d,]+(?:\.\d\d)?(?=円|\))", ex["facts"]).group(0)
            self.assertIn(amt1, chk)
            self.assertIn(amt1, P["output_example"])
            self.assertIn(ex["deadline"], P["output_example"])
            # 2通目：請求書番号・合計・発行日・支払期限はサンプル請求書と一致
            exp = json.loads((d / "expected.json").read_text(encoding="utf-8"))["invoice"]
            inv = (d / "invoice_kawasemi_2026-10.txt").read_text(encoding="utf-8")
            tot = fmt(exp["total"], lang)
            self.assertIn(exp["number"], inv)
            self.assertIn(tot, inv)
            due = datetime.date.fromisoformat(exp["due"])
            due_txt = f"{due.month}月{due.day}日" if lang == "ja" else f"November {due.day}"
            self.assertIn(due_txt, steps)
            for v in (exp["number"], tot):
                self.assertIn(v, steps)
                self.assertIn(v, chk)
            # 3通目：経費一覧の会食の行（日付・人数・金額）と一致
            rows = list(csv.reader(open(d / "expenses_2026-10.csv", encoding="utf-8-sig")))[1:]
            dinner = [r for r in rows if r[0] == "2026-10-05"]
            self.assertEqual(len(dinner), 1)
            self.assertIn("4", dinner[0][1])
            self.assertIn(fmt(dinner[0][2], lang), steps)
            self.assertIn(fmt(dinner[0][2], lang), chk)
            # 期限の曜日はすべて実際のカレンダーどおり（2026年）
            dates = re.findall(r"11月(\d+)日（(.)）", steps) if lang == "ja" else \
                [(m[1], m[0]) for m in re.findall(r"(\w+day), November (\d+)", steps)]
            self.assertGreaterEqual(len(dates), 3)
            for day, wd in dates:
                real = datetime.date(2026, 11, int(day)).weekday()
                self.assertEqual(wd, WD[lang][real], f"{lang} 11/{day}")
            # 期限はいずれも事実の日付より後
            self.assertTrue(all(datetime.date(2026, 11, int(x)) > datetime.date(2026, 10, 31) for x, _ in dates))


class TestDay13(unittest.TestCase):
    """Day 13 教材（議事録）の件数・担当・期限・曜日を、会議メモと ACC-009 の出力例に照合する。"""
    def test_lesson_day13(self):
        import datetime
        KEY = {
            "ja": {"rows": [("田中", "11/14"), ("鈴木", "今月中"), ("佐藤", "来週の部長会"), ("各自", "次回")],
                   "steps": ["田中さん", "鈴木さん", "佐藤部長", "各自", "4件", "今月中", "来週の部長会", "11/14は土曜日", "25日", "未決事項"],
                   "chk": ["4件", "25日", "11/14", "今月中", "来週の部長会", "11/18（水）10時"],
                   "proposal": "経費精算の締め日を毎月25日に統一", "heads": ("1. 決定事項", "3. 未決事項", "4. 次回")},
            "en": {"rows": [("Tanaka", "11/14"), ("Suzuki", "Within this month"), ("Sato", "next week's managers' meeting"), ("Everyone", "next meeting")],
                   "steps": ["Tanaka", "Suzuki", "Sato", "everyone", "There are 4", "Within this month", "next week's managers' meeting", "11/14 is a Saturday", "the 25th", "open items"],
                   "chk": ["4 actions", "the 25th", "11/14", "this month", "next week's meeting", "11/18 (Wed) 10:00"],
                   "proposal": "the expense claim cutoff to the 25th", "heads": ("1. Decisions", "3. Open items", "4. Next meeting")},
        }
        for lang in LANGS:
            k = KEY[lang]
            b = C.bundle(lang)
            l = next(x for x in b["lessons"] if x["day"] == 13)
            self.assertEqual(l["main_prompt"], "ACC-009")
            self.assertFalse(l["expert_review"]["required"])
            self.assertIn("meeting_notes_2026-11-04.txt", l["sample_data"])
            memo = (ROOT / "sample-data" / lang / "meeting_notes_2026-11-04.txt").read_text(encoding="utf-8")
            out = {p["id"]: p for p in b["prompts"]}["ACC-009"]["output_example"]
            # 出力例の宿題は4件で、担当・期限が会議メモの同じ行に書かれている
            rows = [[c.strip() for c in r.strip("|").split("|")] for r in out.splitlines() if re.match(r"\| \d", r)]
            self.assertEqual(len(rows), len(k["rows"]))
            for row, (owner, due) in zip(rows, k["rows"]):
                self.assertIn(owner, row[2])
                self.assertIn(due.lower(), row[3].lower())
                self.assertTrue(any(owner in m and due.lower() in m.lower() for m in memo.splitlines()), f"{lang} {owner}/{due}")
                # 引用（「…」や ... で省略した前後）は会議メモの原文にある
                for part in re.split(r"…|\.\.\.", row[4].strip("「」\"")):
                    self.assertIn(part.strip(), memo)
            # 締め日の統一案は未決事項にあり、決定事項にはない
            h1, h3, h4 = k["heads"]
            self.assertIn(k["proposal"], memo)
            self.assertIn("25", out[out.index(h3):out.index(h4)])
            self.assertNotIn("25", out[out.index(h1):out.index("| No")])
            steps = json.dumps(l["steps"], ensure_ascii=False).replace('\\"', '"')
            chk = json.dumps(l["checklist"], ensure_ascii=False).replace('\\"', '"')
            for v in k["steps"]:
                self.assertIn(v, steps, lang)
            for v in k["chk"]:
                self.assertIn(v, chk, lang)
            # 教材で触れる曜日が実際のカレンダーどおり（11/14＝土、11/18＝水）
            self.assertEqual(datetime.date(2026, 11, 14).weekday(), 5)
            self.assertEqual(datetime.date(2026, 11, 18).weekday(), 2)
            self.assertIn("11/18", memo)


class TestDay14(unittest.TestCase):
    """Day 14 教材（決算資料の要約）と ACC-021 の数値を、月次損益CSVと上期決算報告書の本文から再計算した値に照合する。"""
    def test_lesson_day14(self):
        num = lambda t: Decimal(t.replace(",", "").replace("+", ""))  # noqa: E731
        pct = lambda a, b: str((a / b * 100).quantize(Decimal("0.01"), rounding="ROUND_HALF_UP"))  # noqa: E731
        ROWS = {"ja": ["売上高", "売上原価", "売上総利益", "販管費合計", "営業利益"],
                "en": ["Revenue", "Cost of sales", "Gross profit", "Total SG&A", "Operating profit"]}
        for lang in LANGS:
            b = C.bundle(lang)
            l = next(x for x in b["lessons"] if x["day"] == 14)
            P = {p["id"]: p for p in b["prompts"]}["ACC-021"]
            self.assertEqual(l["main_prompt"], "ACC-021")
            self.assertIn("half_year_report_2026.txt", l["sample_data"])
            self.assertIn("half_year_report_2026.txt", P["input_example"]["document"])
            self.assertTrue(l["expert_review"]["required"])
            self.assertEqual(l["expert_review"]["status"], "pending")
            d = ROOT / "sample-data" / lang
            doc = (d / "half_year_report_2026.txt").read_text(encoding="utf-8")
            pl = list(csv.DictReader(open(d / "monthly_pl_2026.csv", encoding="utf-8-sig")))[:6]
            tbl = {}
            for r in ROWS[lang]:
                cells = [c.strip() for c in next(x for x in doc.splitlines() if x.startswith(r + " | ")).split("|")]
                cur, prev, chg = map(num, cells[1:])
                self.assertEqual(cur, sum(Decimal(m[r]) for m in pl), f"{lang} {r}: 月次損益4〜9月の合計")
                self.assertEqual(cur - prev, chg, f"{lang} {r}")
                tbl[r] = (cur, prev, chg)
            s, cg, g, sg, op = (tbl[r] for r in ROWS[lang])
            for i in (0, 1):
                self.assertEqual(s[i] - cg[i], g[i])
                self.assertEqual(g[i] - sg[i], op[i])
            # 販管費の内訳の合計が表の販管費合計と一致（3章の数値：当期・前年の順に4項目）
            sec3 = doc[doc.index("\n3. "):doc.index("\n4. ")]
            v = [num(x) for x in re.findall(r"\d{1,3}(?:,\d{3})+(?:\.\d\d)?", sec3)]
            self.assertEqual(len(v), 8)
            self.assertEqual((sum(v[0::2]), sum(v[1::2])), sg[:2])
            # 本文の利益率・進捗率は表から計算した値と一致
            plan = [num(x) for x in re.findall(r"\d{1,3}(?:,\d{3})+(?:\.\d\d)?", doc[doc.index("\n5. "):doc.index("\n6. ")])]
            for x in (pct(g[0], s[0]), pct(g[1], s[1]), pct(s[0], plan[0]), pct(op[0], plan[1])):
                self.assertIn(x + "%", doc)
            # 練習用の誤り：営業利益の増加率だけが本文（約12%）と表で違う
            rate = pct(op[2], op[1])
            self.assertEqual(rate, "10.04")
            self.assertRegex(doc, r"約12%|about 12%")
            self.assertNotIn(rate, doc)
            out = P["output_example"]
            for r in (s, g, sg, op):
                for x in r[:2]:
                    self.assertIn(fmt(x, lang), out)
                self.assertIn("+" + fmt(r[2], lang), out)
                self.assertIn("+" + pct(r[2], r[1]) + "%", out)
            self.assertIn("12%", out)
            # 出力例の金額はすべて資料の本文にある
            for x in re.findall(r"\d{1,3}(?:,\d{3})+(?:\.\d\d)?", out):
                self.assertIn(x, doc, f"{lang} {x}")
            steps, chk = (json.dumps(l[k], ensure_ascii=False) for k in ("steps", "checklist"))
            for x in (fmt(s[0], lang), fmt(op[0], lang), rate + "%", "12%"):
                self.assertIn(x, steps)
                self.assertIn(x, chk)
            for x in (op[2], op[1]):
                self.assertIn(fmt(x, lang), steps)


class TestDay15(unittest.TestCase):
    """Day 15 教材（前月比の増減分析）の数値を、月次損益CSVの9月・10月から再計算した値に照合する。"""
    def test_lesson_day15(self):
        pct = lambda a, b: str((a / b * 100).quantize(Decimal("0.01"), rounding="ROUND_HALF_UP"))  # noqa: E731
        COLS = {"ja": ["売上高", "売上原価", "売上総利益", "人件費", "地代家賃", "広告宣伝費", "その他販管費", "営業利益"],
                "en": ["Revenue", "Cost of sales", "Gross profit", "Payroll", "Rent", "Advertising", "Other SG&A", "Operating profit"]}
        for lang in LANGS:
            b = C.bundle(lang)
            l = next(x for x in b["lessons"] if x["day"] == 15)
            self.assertEqual(l["main_prompt"], "ACC-007")
            self.assertEqual(l["sample_data"], ["monthly_pl_2026.csv", "meeting_notes_2026-11-04.txt"])
            self.assertTrue(l["expert_review"]["required"])
            self.assertEqual(l["expert_review"]["status"], "pending")
            d = ROOT / "sample-data" / lang
            sep, oct_ = list(csv.DictReader(open(d / "monthly_pl_2026.csv", encoding="utf-8-sig")))[-2:]
            self.assertTrue(sep[list(sep)[0]].endswith("-09") and oct_[list(oct_)[0]].endswith("-10"))
            v = [(Decimal(sep[c]), Decimal(oct_[c])) for c in COLS[lang]]
            chg = [o - s for s, o in v]
            rev, cogs, gross, pay, rent, ad, other, op = v
            # 営業利益の増減＝売上総利益の増減−販管費4項目の増減。人件費と家賃は変わっていない
            self.assertEqual((chg[3], chg[4]), (0, 0))
            self.assertEqual(chg[2] - chg[5] - chg[6], chg[7])
            j = lambda k: json.dumps(l[k], ensure_ascii=False)  # noqa: E731
            F = lambda x: fmt(abs(x), lang)  # noqa: E731
            steps, chk, quiz, miss = j("steps"), j("checklist"), j("quiz"), j("mistakes")
            ad_pct = pct(chg[5], ad[0]) + "%"
            for x in (F(chg[2]), F(chg[5]), F(chg[6]), F(chg[7]), F(ad[0]), ad_pct):
                self.assertIn(x, steps)
            for x in (F(chg[7]), F(op[0]), F(op[1]), ad_pct, pct(gross[0], rev[0]) + "%", pct(gross[1], rev[1]) + "%"):
                self.assertIn(x, chk)
            # 理解度テスト：正解の選択肢と、誤りの選択肢の作り方（当月で割る・当月÷前月）
            wrong, ratio = pct(chg[5], ad[1]) + "%", pct(ad[1], ad[0]) + "%"
            q1, q2 = l["quiz"][0], l["quiz"][1]
            for c, x in zip(q1["choices"], (wrong, ad_pct, ratio)):
                self.assertIn(x, c)
            self.assertEqual(q1["answer"], 1)
            self.assertIn(wrong, miss)
            self.assertGreater(chg[1], chg[0])
            self.assertLess(chg[2], 0)
            self.assertEqual(q2["answer"], 2)
            for x in (F(chg[0]), F(chg[1])):
                self.assertIn(x, q2["explain"])
            # 応用プロンプトの分け方で、2つの合計が売上総利益の増減と一致する
            r0, r1 = gross[0] / rev[0], gross[1] / rev[1]
            self.assertEqual(chg[0] * r0 + rev[1] * (r1 - r0), chg[2])
            # 教材に出る金額は、CSVの値か増減額だけ
            allowed = {F(x) for p in v for x in p} | {F(x) for x in chg}
            for x in re.findall(r"\d{1,3}(?:,\d{3})+(?:\.\d\d)?", steps + chk + quiz + miss):
                self.assertIn(x, allowed, f"{lang} {x}")
            # 必須の「比較する月」に入れる値を、送る手順の中で示している
            p = next(x for x in b["prompts"] if x["id"] == "ACC-007")
            send = next(s["detail"] for s in l["steps"] if s.get("send"))
            self.assertIn(next(f["label"] for f in p["form_fields"] if f["key"] == "months"), send)
            self.assertIn(p["input_example"]["months"], send)
            # 背景に足す1行の根拠が会議メモにある
            memo = (d / "meeting_notes_2026-11-04.txt").read_text(encoding="utf-8")
            self.assertRegex(memo, r"広告宣伝費.*営業部に理由を確認" if lang == "ja" else r"Advertising.*ask Sales why")


class TestDay16(unittest.TestCase):
    """Day 16 教材（KPI分析）の比率を、月次損益CSVの全7か月から再計算した値に照合する。"""
    def test_lesson_day16(self):
        rate = lambda a, b: str((a / b * 100).quantize(Decimal("0.01"), rounding="ROUND_HALF_UP")) + "%"  # noqa: E731
        for lang in LANGS:
            b = C.bundle(lang)
            l = next(x for x in b["lessons"] if x["day"] == 16)
            self.assertEqual(l["main_prompt"], "ACC-015")
            self.assertEqual(l["sample_data"], ["monthly_pl_2026.csv"])
            self.assertFalse(l["expert_review"]["required"])
            rows = list(csv.reader(open(ROOT / "sample-data" / lang / "monthly_pl_2026.csv", encoding="utf-8-sig")))
            # 教材のセル番地（見出し＝1行目、9月＝7行目、10月＝8行目、K列は空き）がCSVの並びと合っている
            self.assertEqual(len(rows), 8)
            self.assertEqual((len(rows[0]), rows[6][0], rows[7][0]), (10, "2026-09", "2026-10"))
            names = [rows[0][i] for i in (1, 3, 6, 9)]
            self.assertEqual(names, {"ja": ["売上高", "売上総利益", "広告宣伝費", "営業利益"],
                                     "en": ["Revenue", "Gross profit", "Advertising", "Operating profit"]}[lang])
            v = [[Decimal(r[i]) for i in (1, 3, 6, 9)] for r in rows[1:]]
            gm, ad, op = ([rate(m[k], m[0]) for m in v] for k in (1, 2, 3))
            j = lambda k: json.dumps(l[k], ensure_ascii=False)  # noqa: E731
            steps, chk, quiz = j("steps"), j("checklist"), j("quiz")
            for x in ("K8", "=D8/B8", "K2", "K7", gm[-1]):
                self.assertIn(x, steps)
            self.assertEqual(v[-1][1] / v[-1][0], Decimal("0.37"))
            self.assertEqual(set(gm[:-1]), {"40.00%"})
            self.assertIn("40.00%", steps)
            for c, k in zip(l["checklist"], (gm, ad, op)):
                self.assertLess(c.index(k[-2]), c.index(k[-1]))
            # 理解度テスト：正解と、誤りの選択肢の作り方（売上総利益率・売上総利益で割る）、4〜9月の幅
            q1, q2 = l["quiz"][0], l["quiz"][1]
            self.assertEqual(q1["choices"], [gm[-1], rate(v[-1][3], v[-1][1]), op[-1]])
            self.assertEqual(q1["answer"], 2)
            for i in (0, 1, 3):
                self.assertIn(fmt(v[-1][i], lang), q1["q"])
            num = lambda x: Decimal(x.rstrip("%"))  # noqa: E731
            lo, hi = min(ad[:-1], key=num), max(ad[:-1], key=num)
            for x in (lo, hi, ad[-1]):
                self.assertIn(x, q2["q"])
            self.assertGreater(num(ad[-1]), num(hi))
            self.assertEqual(q2["answer"], 0)
            # 教材に出る率は、上で計算した値だけ
            allowed = set(gm + ad + op) | {q1["choices"][1]}
            for x in re.findall(r"\d+\.\d\d%", steps + chk + quiz + j("mistakes")):
                self.assertIn(x, allowed, f"{lang} {x}")
            # 必須欄の名前と入力値を、送る手順の中で示している
            p = next(x for x in b["prompts"] if x["id"] == "ACC-015")
            send = next(s["detail"] for s in l["steps"] if s.get("send"))
            self.assertIn(next(f["label"] for f in p["form_fields"] if f["key"] == "business"), send)
            self.assertIn(p["input_example"]["business"], send)

    def test_formula_is_read_aloud(self):
        # 日本語の音声合成は「=」「/」を読まないので、割り算の式は読みに直してから渡す
        src = (ROOT / "video-factory" / "pipeline.py").read_text(encoding="utf-8")
        ns = {"re": re}
        exec(src[src.index("def tts_clean("):src.index("_kokoro = None")], ns)
        self.assertIn("イコール、D8、スラッシュ、B8", ns["tts_reading"]("K8のセルに =D8/B8 と入れます。", "ja"))
        self.assertIn("=D8/B8", ns["tts_clean"]("K8のセルに =D8/B8 と入れます。", "ja"))  # 字幕は式のまま
        self.assertIn("=D8/B8", ns["tts_reading"]("type =D8/B8 in cell K8", "en"))


class TestSpokenMarks(unittest.TestCase):
    """音声合成が読み飛ばす・取り違える記号（＝ − 〜 × 日付の / など）を読みに直す（T-037）。字幕は元の表記のまま。"""
    def setUp(self):
        src = (ROOT / "video-factory" / "pipeline.py").read_text(encoding="utf-8")
        self.ns = {"re": re}
        exec(src[src.index("def tts_clean("):src.index("_kokoro = None")], self.ns)

    def test_known_cases(self):
        for lang, text, want in (
                ("ja", "銀行2,444,352−帳簿2,288,000＝差額156,352", "銀行2,444,352マイナス帳簿2,288,000イコール差額156,352"),
                ("ja", "帳簿修正：−660＋132,000", "帳簿修正：マイナス660＋132,000"),
                ("ja", "データは2〜21行目、F2〜F5", "データは2から21行目、F2からF5"),
                ("ja", "判断が×（AIを使わない）、15,000×2", "判断がバツ（AIを使わない）、15,000×2"),
                ("ja", "11/14は土曜日、追加8,000円/時間", "11月14日は土曜日、追加1時間あたり8,000円"),
                ("en", "bank 24,443.52 - books 22,880.00 = 1,563.52", "bank 24,443.52 minus books 22,880.00 = 1,563.52"),
                ("en", "(5,100.00-495.00), rows 2-21, -6.60", "(5,100.00 minus 495.00), rows 2 to 21, minus 6.60"),
                ("en", "marked × (no AI), 150.00 × 2", "marked with a cross (no AI), 150.00 × 2")):
            self.assertEqual(self.ns["tts_reading"](text, lang), want)

    def test_names_and_numbers_untouched(self):
        for lang in ("ja", "en"):
            for text in ("cash_ledger_2026-10.csv", "KS-2026-1031", "ACC-017", "2026-10-05 Client dinner", "Ctrl+A"):
                self.assertEqual(self.ns["tts_reading"](text, lang), text)

    def test_no_unread_mark_left(self):
        for lang, bad in (("ja", r"[＝−]|[\dA-Z]〜[\dA-Z]|×（"), ("en", r"\w - \w|\d\.\d\d-\d|rows? \d+-\d|× \(")):
            for f in sorted((ROOT / "video-factory" / "storyboards" / lang).glob("*.json")):
                for s in json.loads(f.read_text(encoding="utf-8"))["scenes"]:
                    self.assertNotRegex(self.ns["tts_reading"](s["narration"], lang), bad, f.name)


class TestJapaneseSubtitles(unittest.TestCase):
    """日本語字幕の区切り（T-035）：ファイル名・金額・英単語・カタカナ語の途中で行や表示が切れない。"""
    @classmethod
    def setUpClass(cls):
        src = (ROOT / "video-factory" / "pipeline.py").read_text(encoding="utf-8")
        cls.ns = {"re": re}
        exec(src[src.index("def tts_clean("):src.index("_kokoro = None")], cls.ns)
        exec(src[src.index("def sub_width("):src.index("def ts_ass(")], cls.ns)

    def check(self, text, where=""):
        cues = self.ns["split_sub"](text, "ja")
        flat = lambda x: re.sub(r"\s", "", x)  # noqa: E731
        clean = self.ns["tts_clean"](text, "ja")
        self.assertEqual(flat("".join(c[0] for c in cues)), flat(clean), where)  # 文字の欠落・重複がない
        lines = [x for c in cues for x in c[1].split("\\N")]
        for x in lines:
            self.assertLessEqual(self.ns["sub_width"](x), 19, f"{where} {x}")
        for w in re.findall(r"[A-Za-z0-9_.,%\-]{2,}|[ァ-ヶー]{2,}", clean):
            self.assertTrue(any(w in x for x in lines), f"{where} 「{w}」が途中で切れている")
        return lines

    def test_known_cases(self):
        self.check("monthly_pl_2026.csv の中身を見出しごと全部貼り、AIに送ります。")
        self.check("service_agreement_shirasagi.txt を開き、全文を契約書の本文に貼り付けて、AIに送ります。")
        lines = self.check("表のすべての行に条項番号と原文の引用がある 金額（月額220,000円・追加8,000円/時間）と率（年14.6%）が一致")
        self.assertTrue(any("220,000円" in x for x in lines))

    def test_all_narrations(self):
        files = sorted((ROOT / "video-factory" / "storyboards" / "ja").glob("*.json"))
        self.assertTrue(files)
        for f in files:
            for sc in json.loads(f.read_text(encoding="utf-8"))["scenes"]:
                self.check(sc["narration"], f.stem)


class TestStateProducts(unittest.TestCase):
    """STATE.json の商品情報を教材データから数え直す処理（orchestrator finish）。"""
    def test_sync_products(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import orchestrator
        st = {"products": {"accounting-28days": {"lessons_complete": [1], "prompts": 1, "sale_status": "not_on_sale"}}}
        orchestrator.sync_products(st)
        acc, b = st["products"]["accounting-28days"], C.bundle("ja")
        self.assertEqual(acc["lessons_complete"], sorted(l["day"] for l in b["lessons"]))
        self.assertEqual(acc["prompts"], len(b["prompts"]))
        self.assertEqual(acc["sale_status"], "not_on_sale")  # 販売状態は変えない



class TestDay17(unittest.TestCase):
    """Day 17 教材（キャッシュフロー予測）の残高・不足額・式の番地を、資金繰りCSVから再計算した値に照合する。"""
    def test_lesson_day17(self):
        for lang in LANGS:
            b = C.bundle(lang)
            l = next(x for x in b["lessons"] if x["day"] == 17)
            self.assertEqual((l["main_prompt"], l["sample_data"]), ("ACC-017", ["cash_plan_inputs_2026-11.csv"]))
            self.assertEqual((l["expert_review"]["required"], l["expert_review"]["status"]), (True, "pending"))
            rows = list(csv.reader(open(ROOT / "sample-data" / lang / "cash_plan_inputs_2026-11.csv", encoding="utf-8-sig")))
            # 式 =C2+C3-SUM(C4:C10) の番地：期首＝2行目、入金＝3行目だけ、出金＝4〜10行目、C〜E列が3か月、11行目は空き
            kind = {"ja": ("期首", "入金", "出金"), "en": ("Opening", "In", "Out")}[lang]
            self.assertEqual([r[0] for r in rows[1:]], [kind[0], kind[1]] + [kind[2]] * 7)
            self.assertEqual(rows[0][2:], ["2026-11", "2026-12", "2027-01"])
            first, last = {"ja": ("10月末の預金残高", "借入金の返済"), "en": ("Bank balance at Oct 31", "Loan repayment")}[lang]
            self.assertIn(first, rows[1][1])
            self.assertEqual(rows[9][1], last)
            opening = Decimal(rows[1][2])
            inn = [Decimal(rows[2][2 + i]) for i in range(3)]
            out = [sum(Decimal(r[2 + i]) for r in rows[3:]) for i in range(3)]
            close, bal = [], opening
            for i in range(3):
                bal += inn[i] - out[i]
                close.append(bal)
            mn = Decimal({"ja": 1000000, "en": 10000}[lang])
            short = [mn - x for x in close]
            self.assertLess(short[0], 0)
            f = lambda x: fmt(x, lang)  # noqa: E731
            steps = l["steps"]
            for x in ("C11", "=C2+C3-SUM(C4:C10)", str(close[0]), f(close[0])):
                self.assertIn(x, steps[1]["detail"])
            for x in ("=C11", "=D11", "D2", "E2", str(close[1]), str(close[2])):
                self.assertIn(x, steps[2]["detail"])
            for x in short[1:]:
                self.assertIn(f(x), steps[3]["detail"])
                self.assertIn(f(x), l["checklist"][2])
            pos = [l["checklist"][0].index(f(x)) for x in close]
            self.assertEqual(pos, sorted(pos))
            # 理解度テスト：正解と、誤りの選択肢の作り方
            nums = lambda s: [Decimal(x.replace(",", "")) for x in re.findall(r"-?\d[\d,]*(?:\.\d+)?", s)]  # noqa: E731
            q1, q2, q3 = l["quiz"]
            self.assertEqual([nums(c)[0] for c in q1["choices"]],
                             [close[0] - inn[1] + out[1], close[1], opening + inn[1] - out[1]])
            for x in (close[0], inn[1], out[1]):
                self.assertIn(f(x), q1["q"])
            self.assertEqual([nums(c)[0] for c in q2["choices"]], [short[1], short[2], short[1] + short[2]])
            self.assertGreater(short[2], short[1])
            late = inn[1] / 10
            self.assertEqual([abs(nums(c)[0]) for c in q3["choices"]], [close[1], close[2], late - close[1]])
            self.assertLess(close[1] - late, 0)
            self.assertIn(f(late), q3["explain"])
            self.assertEqual([q["answer"] for q in l["quiz"]], [1, 1, 2])
            # 教材に出る桁区切りつきの金額は、上で計算した値だけ
            allowed = {abs(x) for x in close + short[1:] + inn + out + [opening, mn, late, late - close[1], short[1] + short[2]]}
            allowed |= {nums(c)[0] for c in q1["choices"]}
            text = json.dumps([l[k] for k in ("steps", "checklist", "mistakes", "quiz")], ensure_ascii=False)
            for x in re.findall(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?", text):
                self.assertIn(Decimal(x.replace(",", "")), allowed, f"{lang} {x}")
            # 必須欄の名前と入力値を、送る手順の中で示している。応用プロンプトの項目名はCSVと同じ
            p = next(x for x in b["prompts"] if x["id"] == "ACC-017")
            send = next(s["detail"] for s in steps if s.get("send"))
            label = next(x["label"] for x in p["form_fields"] if x["key"] == "min_balance")
            self.assertIn(re.split(r"[（(]", label)[0].strip(), send)
            self.assertIn(p["input_example"]["min_balance"], send)
            self.assertIn(rows[2][1], l["advanced_prompts"][0]["prompt"])

    def test_sum_formula_is_read_aloud(self):
        src = (ROOT / "video-factory" / "pipeline.py").read_text(encoding="utf-8")
        ns = {"re": re}
        exec(src[src.index("def tts_clean("):src.index("_kokoro = None")], ns)
        s = "C11のセルに =C2+C3-SUM(C4:C10) と入れます。"
        self.assertIn("イコール、C2、プラス、C3、マイナス、サム、C4、から、C10、", ns["tts_reading"](s, "ja"))
        self.assertIn("=C2+C3-SUM(C4:C10)", ns["tts_clean"](s, "ja"))  # 字幕は式のまま
        self.assertIn("C3 minus sum of (C4 to C10)", ns["tts_reading"]("type =C2+C3-SUM(C4:C10) in cell C11", "en"))


class TestStepOrder(unittest.TestCase):
    """操作手順の並び順（T-029）：共通手順「貼り付けて送信」は、AI に送る手順の中に1回だけ出て、結果を確かめる手順より前にある。"""
    def test_paste_and_send_sits_in_send_step(self):
        for lang in LANGS:
            b = C.bundle(lang)
            pas = b["common_steps"]["paste_and_send"]
            for l in b["lessons"]:
                sends = [i for i, s in enumerate(l["steps"]) if s.get("send")]
                self.assertEqual(len(sends), 1, f"{lang} Day {l['day']}: send=true は1件だけ")
                i = sends[0]
                self.assertLess(i, len(l["steps"]) - 1, f"{lang} Day {l['day']}: 送信のあとに確認の手順がある")
                txt = l["steps"][i]["action"] + " " + l["steps"][i]["detail"]
                self.assertRegex(txt, r"送" if lang == "ja" else r"(?i)\bsend\b", f"{lang} Day {l['day']}")
                md = (ROOT / "products" / "accounting" / lang / f"day{l['day']:02d}.md").read_text(encoding="utf-8")
                pos = [md.index(f"**{s['action']}**") for s in [l["steps"][i], *pas, l["steps"][i + 1]]]
                self.assertEqual(pos, sorted(pos), f"{lang} Day {l['day']}: 生成物の並び順")
                self.assertEqual(md.count(f"**{pas[-1]['action']}**"), 1)


class TestSalesCountries(unittest.TestCase):
    """T-038 販売する国の許可リスト：出典の件数と一致・重複なし・承認前は draft のまま・画面用データと一致"""
    def test_allow_list(self):
        d = json.loads((ROOT / "data" / "sales_countries.json").read_text(encoding="utf-8"))
        self.assertEqual({k: len(v) for k, v in d["allow"].items()},
                         {"Africa": 9, "Asia Pacific": 28, "Europe": 11, "European Union": 27, "Latin America and the Caribbean": 5, "North America": 2})
        allow = [c for cs in d["allow"].values() for c in cs]
        self.assertEqual(len(allow), len(set(allow)))
        self.assertEqual(len(d["all"]), len(set(d["all"])))
        self.assertLessEqual(set(allow) | set(d["aliases"]) | {d["home"]}, set(d["all"]))
        self.assertIn(d["home"], allow)
        self.assertFalse({"BR", "AE"} & set(allow), "税の代行がない国は許可リストに入れない")
        a003 = next(i for i in json.loads((ROOT / "APPROVALS.json").read_text(encoding="utf-8"))["items"] if i["id"] == "A-003")
        if a003["status"] != "approved":
            self.assertEqual(d["status"], "draft", "A-003 の承認前に確定扱いにしない")
        for lang in LANGS:
            s = (ROOT / "web-app" / "assets" / "data" / f"{lang}.js").read_text(encoding="utf-8")
            web = json.loads(s[len("window.AIW="):].rstrip().rstrip(";"))["sales"]
            self.assertEqual((web["status"], web["allow"], web["all"]), (d["status"], sorted(allow), d["all"]))
