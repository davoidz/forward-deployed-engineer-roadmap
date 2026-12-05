"""Every input the k01 tests reject must be named in its README (review finding 6)."""

import re
from pathlib import Path

K01 = Path(__file__).resolve().parent.parent / "exercises" / "phase1" / "k01_amounts"


def test_readme_names_every_rejected_input():
    tests = (K01 / "test_amounts.py").read_text(encoding="utf-8")
    block = re.search(r'parametrize\("text", \[(.*?)\]\)\ndef test_rejects_non_amounts', tests, re.S).group(1)
    rejected = [s for s in re.findall(r'"([^"]*)"', block) if s.strip()]
    readme = (K01 / "README.md").read_text(encoding="utf-8")
    missing = [s for s in rejected if f'`"{s}"`' not in readme]
    assert not missing, missing
