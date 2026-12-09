import csv, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "quality-control"))
import field_test as FT


class FieldTestLog(unittest.TestCase):
    def test_log_format(self):
        FT.build()
        rows, errors = FT.read_log()
        self.assertEqual(errors, [])
        with open(FT.LOG, encoding="utf-8") as f:
            self.assertEqual(next(csv.reader(f)), FT.COLUMNS)

    def test_checklists_cover_all_prompts(self):
        FT.build()
        _, total, _ = FT.summary()
        for lang, ids in total.items():
            text = (FT.FT / f"checklist_{lang}.md").read_text(encoding="utf-8")
            for i in ids:
                self.assertIn(f"## {i} ", text)

    def test_rows_reference_known_prompts(self):
        rows, _ = FT.read_log()
        _, total, _ = FT.summary()
        for r in rows:
            self.assertIn(r["prompt_id"], total.get(r["lang"], []), r)
            self.assertTrue(r["tester_role"].strip(), "tester_role は役割を書く（個人名は不可）")


if __name__ == "__main__":
    unittest.main()
