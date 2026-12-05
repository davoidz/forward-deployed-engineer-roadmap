"""The Phase 1 gate folder must import its own modules first (review finding 1)."""

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_gate_module_wins_over_kata_module_of_same_name(tmp_path):
    shutil.copytree(ROOT / "exercises", tmp_path / "exercises")
    shutil.copy(ROOT / "pyproject.toml", tmp_path / "pyproject.toml")
    gate = tmp_path / "exercises" / "phase1" / "gate"
    (gate / "store.py").write_text("WHERE = 'gate'\n")
    (gate / "validate.py").write_text("OK = True\n")
    (gate / "test_mine.py").write_text(
        "import store\nimport validate\n\n"
        "def test_imports():\n    assert store.WHERE == 'gate'\n    assert validate.OK\n"
    )
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", str(gate / "test_mine.py")],
        cwd=tmp_path, capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
