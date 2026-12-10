"""T-009 匿名集計（scripts/usage_aggregate.py）のテスト。個人情報が集計結果に残らないことを確認する。"""
import json, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import usage_aggregate as ua

LANGS = {"ja", "en"}


def rec(**kw):
    r = {"schema": "aiw-usage/1", "lang": "ja", "from": "2026-12-01", "to": "2026-12-02",
         "counts": {"copy": 4, "view_lesson": 3}, "prompts": {"ACC-008": {"copy": 4}},
         "lessons": {"1": {"view_lesson": 3, "done": 3, "quiz": 3, "quiz_score": 5, "quiz_total": 6}}, "search_no_result": 1}
    r.update(kw)
    return r


class UsageAggregateTest(unittest.TestCase):
    def agg(self, *recs):
        return ua.aggregate([(f"f{i}.json", r) for i, r in enumerate(recs)], LANGS)

    def test_valid_sums(self):
        res = self.agg(rec(), rec(**{"from": "2026-11-30"}))
        L = res["languages"]["ja"]
        self.assertEqual((L["reports"], L["counts"]["copy"], L["from"], L["search_no_result"]), (2, 8, "2026-11-30", 2))
        self.assertEqual(L["top_copied_prompts"], ["ACC-008"])
        self.assertEqual(L["lessons"]["1"]["done_rate"], 1.0)
        self.assertNotIn("quiz_score", L["lessons"]["1"])

    def test_rejects_free_text_and_unknown_keys(self):
        bad = [rec(q="山田 太郎"), rec(prompts={"山田様": {"copy": 1}}), rec(counts={"search:請求書": 1}),
               rec(lessons={"99": {"view_lesson": 1}}), rec(lang="xx"), rec(schema="other"), rec(**{"from": "2026-12-01T10:00"}),
               rec(counts={"copy": -1}), rec(counts={"copy": True}), None]
        res = self.agg(*bad)
        self.assertEqual(len(res["rejected"]), len(bad))
        self.assertEqual(res["languages"], {})
        self.assertNotIn("山田", json.dumps(res, ensure_ascii=False))

    def test_small_cells_suppressed(self):
        res = self.agg(rec(counts={"copy": 1}, prompts={"ACC-001": {"copy": 1}}, lessons={"2": {"view_lesson": 2}}))
        L = res["languages"]["ja"]
        self.assertEqual(L["prompts"]["ACC-001"]["copy"], "<3")
        self.assertEqual(L["top_copied_prompts"], [])
        self.assertIsNone(L["lessons"]["2"]["done_rate"])

    def test_feedback_masked(self):
        fb = {"schema": "aiw-usage/1", "lang": "ja", "kind": "feedback", "date": "2026-12-10",
              "text": "連絡は taro@example.com / 090-1234-5678 / https://x.example/a 口座1234567" + "あ" * 600}
        res = self.agg(fb, dict(fb, extra="x"))
        self.assertEqual(len(res["feedback"]), 1)
        t = res["feedback"][0]["text"]
        for s in ("taro@", "090-1234", "https://", "1234567"):
            self.assertNotIn(s, t)
        self.assertLessEqual(len(t), 500)
        self.assertEqual(res["rejected"][0]["reason"], "feedback keys")


if __name__ == "__main__":
    unittest.main()
