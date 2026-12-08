#!/usr/bin/env python3
"""定型チェック。research: 調査ファイルに 確認日・出典URL・事実/推測の区別 があるか。"""
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def research():
    bad = []
    for p in sorted((ROOT / "research").rglob("*.md")):
        t = p.read_text(encoding="utf-8")
        if not re.search(r"確認日|checked", t): bad.append(f"{p.name}: 確認日なし")
        if not re.search(r"https?://", t): bad.append(f"{p.name}: 出典URLなし")
        if not re.search(r"【事実】|【推測】|Fact|Inference", t): bad.append(f"{p.name}: 事実/推測の区別なし")
    print("\n".join(bad) or "research ok")
    return 4 if bad else 0

if __name__ == "__main__":
    sys.exit({"research": research}[sys.argv[1]]())
