"""Parse and check the program's week-by-week task lines.

Task line format, inside any program/NN-*.md or program/continuous.md file:

    - [ ] W02-3 | 3h | Title text | kind

The kind is optional (default "task"). See KINDS for the allowed values.
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path

KINDS = {"task", "gate", "read", "cert", "oss", "drill", "job"}
CONTINUOUS_PHASE = 9
GATED_PHASES = range(0, 6)

LINE_RE = re.compile(
    r"^- \[[ x]\] (W(\d{2})-\d+) \| (\d+(?:\.\d+)?)h \| (.+?)(?: \| (\w+))?\s*$"
)


@dataclass(frozen=True)
class PlanTask:
    id: str
    week: int
    phase: int
    hours: float
    title: str
    kind: str


def _phase_of(path: Path) -> int:
    if path.name == "continuous.md":
        return CONTINUOUS_PHASE
    prefix = path.name[:2]
    if not prefix.isdigit():
        raise ValueError(f"{path}: cannot infer phase from file name")
    return int(prefix)


def parse_file(path: Path) -> list[PlanTask]:
    phase = _phase_of(path)
    tasks = []
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not re.match(r"^- \[[ x]\] W", line):
            continue
        m = LINE_RE.match(line)
        if not m:
            raise ValueError(f"{path}:{lineno}: malformed task line: {line!r}")
        task_id, week, hours, title, kind = m.groups()
        kind = kind or "task"
        if kind not in KINDS:
            raise ValueError(f"{path}:{lineno}: unknown kind {kind!r}")
        tasks.append(PlanTask(task_id, int(week), phase, float(hours), title.strip(), kind))
    return tasks


def load_plan(program_dir: Path) -> list[PlanTask]:
    files = sorted(program_dir.glob("[0-9][0-9]-*.md"))
    cont = program_dir / "continuous.md"
    if cont.exists():
        files.append(cont)
    tasks: list[PlanTask] = []
    for f in files:
        tasks.extend(parse_file(f))
    return tasks


def check_plan(tasks: list[PlanTask], weeks: int = 26, low: float = 18, high: float = 22) -> list[str]:
    problems = []
    for task_id, n in Counter(t.id for t in tasks).items():
        if n > 1:
            problems.append(f"{task_id}: duplicate id ({n} times)")

    per_week: dict[int, float] = defaultdict(float)
    for t in tasks:
        per_week[t.week] += t.hours
    for w in range(1, weeks + 1):
        total = per_week.get(w, 0.0)
        if total == 0:
            problems.append(f"W{w:02d}: no tasks")
        elif not low <= total <= high:
            problems.append(f"W{w:02d}: {total:g}h planned, expected {low:g}-{high:g}h")
    for w in sorted(per_week):
        if w > weeks:
            problems.append(f"W{w:02d}: beyond the {weeks}-week program")

    phases = {t.phase for t in tasks}
    for p in sorted(phases & set(GATED_PHASES)):
        gates = sum(1 for t in tasks if t.phase == p and t.kind == "gate")
        if gates != 1:
            problems.append(f"phase {p}: {gates} gate tasks, expected exactly 1")
    return problems


def _sort_key(t: PlanTask) -> tuple[int, int]:
    return (t.week, int(t.id.split("-")[1]))


def seed(tasks: list[PlanTask]) -> dict:
    return {"version": 1, "tasks": [asdict(t) for t in sorted(tasks, key=_sort_key)]}


def main(argv: list[str]) -> int:
    if not argv or argv[0] not in {"check", "seed"}:
        print("usage: python -m tools.plan check|seed [program_dir]", file=sys.stderr)
        return 2
    program_dir = Path(argv[1]) if len(argv) > 1 else Path("program")
    tasks = load_plan(program_dir)
    if argv[0] == "seed":
        print(json.dumps(seed(tasks), ensure_ascii=False, indent=1))
        return 0
    problems = check_plan(tasks)
    for p in problems:
        print(p)
    if not problems:
        print(f"OK: {len(tasks)} tasks")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
