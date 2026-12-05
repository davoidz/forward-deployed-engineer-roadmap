"""Build tracker/index.html from tracker/template.html and the plan seed.

    uv run python -m tools.build_tracker

Run it after changing any file in program/. The seed is written to
tracker/seed.json and inlined in the page, which never fetches it.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from tools.plan import load_plan, seed

PLACEHOLDER = "/*SEED*/null"


def render(template: str, seed_data: dict) -> str:
    count = template.count(PLACEHOLDER)
    if count != 1:
        raise ValueError(f"template must contain {PLACEHOLDER!r} once, found {count}")
    payload = json.dumps(seed_data, ensure_ascii=False).replace("<", "\\u003c")
    return template.replace(PLACEHOLDER, payload)


def main(root: Path = Path(".")) -> int:
    data = seed(load_plan(root / "program"))
    (root / "tracker" / "seed.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    template = (root / "tracker" / "template.html").read_text(encoding="utf-8")
    (root / "tracker" / "index.html").write_text(render(template, data), encoding="utf-8")
    print(f"tracker/index.html: {len(data['tasks'])} tasks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
