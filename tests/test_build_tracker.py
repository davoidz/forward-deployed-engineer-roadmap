import json

import pytest

from tools.build_tracker import PLACEHOLDER, render


def test_render_inlines_seed_as_json():
    seed = {"version": 1, "tasks": [{"id": "W01-1", "title": "a"}]}
    out = render(f"<script>const SEED={PLACEHOLDER};</script>", seed)
    body = out.removeprefix("<script>const SEED=").removesuffix(";</script>")
    assert json.loads(body) == seed


def test_render_escapes_less_than_so_seed_cannot_close_the_script():
    seed = {"tasks": [{"title": "</script><b>x"}]}
    out = render(PLACEHOLDER, seed)
    assert "<" not in out
    assert json.loads(out) == seed


def test_render_requires_exactly_one_placeholder():
    with pytest.raises(ValueError):
        render("<html></html>", {})
    with pytest.raises(ValueError):
        render(PLACEHOLDER + PLACEHOLDER, {})


def test_committed_page_matches_current_plan():
    from pathlib import Path

    from tools.plan import load_plan, seed

    root = Path(__file__).resolve().parent.parent
    template = (root / "tracker" / "template.html").read_text(encoding="utf-8")
    expected = render(template, seed(load_plan(root / "program")))
    actual = (root / "tracker" / "index.html").read_text(encoding="utf-8")
    assert actual == expected, "run: uv run python -m tools.build_tracker"
