import sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "quality-control"))
import backtranslation as BT


class TestBacktranslation(unittest.TestCase):
    def test_records_valid_and_no_open_mismatch(self):
        for lang in ("en",):
            data = BT.load(lang)
            keys = {(t[0], t[1]) for t in BT.targets(lang)}
            for x in data["items"]:
                self.assertIn(x["verdict"], BT.VERDICTS, x)
                self.assertIn((x["id"], x["field"]), keys, f"対象外の記録 {x['id']}.{x['field']}")
                self.assertTrue(x["back"].strip(), x)
            # stale・missing は qc ジョブの作業対象（失敗にしない）。最新の記録に要修正が残っていたら失敗。
            _, errors = BT.evaluate(lang)
            self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
