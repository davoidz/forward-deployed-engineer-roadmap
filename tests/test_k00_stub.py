"""k00 is re-run in weeks 9 and 26 from a clean stub kept in the repo (review finding 4)."""

import importlib.util
from pathlib import Path

import pytest

K00 = Path(__file__).resolve().parent.parent / "exercises" / "phase1" / "k00_baseline"


def test_clean_stub_is_kept_and_unsolved():
    spec = importlib.util.spec_from_file_location("baseline_stub", K00 / "stub" / "baseline.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    with pytest.raises(NotImplementedError):
        module.report(K00 / "invoices.csv")


def test_readme_restores_from_the_stub_not_from_git():
    text = (K00 / "README.md").read_text(encoding="utf-8")
    assert "cp exercises/phase1/k00_baseline/stub/baseline.py exercises/phase1/k00_baseline/baseline.py" in text
    assert "git checkout" not in text
