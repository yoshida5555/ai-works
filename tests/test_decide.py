import subprocess, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import decide

ALL0 = ",".join(f"{k}=0" for k in decide.FLAGS)


class DecideTest(unittest.TestCase):
    def test_all_clear_is_auto(self):
        self.assertEqual(decide.classify(decide.parse_flags(ALL0))[0], "AUTO")

    def test_any_flag_needs_approval(self):
        for k in decide.FLAGS:
            v, hits = decide.classify(decide.parse_flags(ALL0.replace(f"{k}=0", f"{k}=1")))
            self.assertEqual((v, hits), ("APPROVAL", [k]))

    def test_missing_flag_rejected(self):
        with self.assertRaises(SystemExit):
            decide.parse_flags("cost=0")

    def test_record_refuses_approval(self):
        r = subprocess.run([sys.executable, "scripts/decide.py", "record", "--id", "X", "--title", "t", "--choice", "c",
                            "--reason", "r", "--review", "v", "--flags", ALL0.replace("public=0", "public=1")],
                           cwd=Path(__file__).resolve().parent.parent, capture_output=True, text=True)
        self.assertEqual(r.returncode, 3)

    def test_policy_lists_all_flags(self):
        s = (Path(__file__).resolve().parent.parent / "operations" / "DECISION_POLICY.md").read_text(encoding="utf-8")
        for k in decide.FLAGS:
            self.assertIn(k, s)


if __name__ == "__main__":
    unittest.main()
