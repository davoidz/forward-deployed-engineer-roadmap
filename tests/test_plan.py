import json
from pathlib import Path

import pytest

from tools.plan import PlanTask, check_plan, load_plan, parse_file, seed

FIX = Path(__file__).parent / "fixtures" / "program"


def _t(id, week, phase=1, hours=20.0, kind="task", title="x"):
    return PlanTask(id, week, phase, hours, title, kind)


def test_parse_line_fields():
    tasks = parse_file(FIX / "01-fundamentals.md")
    assert tasks[0] == PlanTask("W02-3", 2, 1, 3.0, "Parse amounts kata", "task")


def test_kind_defaults_to_task():
    tasks = parse_file(FIX / "00-setup.md")
    assert tasks[0].kind == "task"
    assert tasks[1].kind == "gate"


def test_half_hours():
    tasks = parse_file(FIX / "01-fundamentals.md")
    assert tasks[1].hours == 1.5


def test_malformed_task_line_raises(tmp_path):
    f = tmp_path / "01-x.md"
    f.write_text("# t\n\n- [ ] W2-1 | 3h | x\n")
    with pytest.raises(ValueError, match=r":3"):
        parse_file(f)


def test_unknown_kind_raises(tmp_path):
    f = tmp_path / "01-x.md"
    f.write_text("- [ ] W02-1 | 3h | x | party\n")
    with pytest.raises(ValueError, match="party"):
        parse_file(f)


def test_continuous_is_phase_9():
    tasks = parse_file(FIX / "continuous.md")
    assert tasks[0].phase == 9


def test_load_plan_reads_all_files():
    ids = {t.id for t in load_plan(FIX)}
    assert ids == {"W01-1", "W01-2", "W02-3", "W02-4", "W02-5", "W02-90"}


def test_fixture_plan_is_clean():
    assert check_plan(load_plan(FIX), weeks=2) == []


def test_check_flags_duplicate_ids():
    tasks = [_t("W01-1", 1, phase=0, kind="gate", hours=10), _t("W01-1", 1, phase=0, hours=10)]
    problems = check_plan(tasks, weeks=1)
    assert any("W01-1" in p and "duplicate" in p for p in problems)


def test_check_flags_week_over_budget():
    tasks = [_t("W01-1", 1, phase=0, kind="gate", hours=23)]
    problems = check_plan(tasks, weeks=1)
    assert any("W01" in p and "23" in p for p in problems)


def test_check_flags_week_under_budget():
    tasks = [_t("W01-1", 1, phase=0, kind="gate", hours=10)]
    problems = check_plan(tasks, weeks=1)
    assert any("W01" in p and "10" in p for p in problems)


def test_check_flags_missing_week():
    tasks = [_t("W01-1", 1, phase=0, kind="gate")]
    problems = check_plan(tasks, weeks=2)
    assert any("W02" in p for p in problems)


def test_check_requires_one_gate_per_phase_0_to_5():
    no_gate = [_t("W01-1", 1, phase=1)]
    assert any("phase 1" in p and "gate" in p for p in check_plan(no_gate, weeks=1))
    two_gates = [_t("W01-1", 1, phase=1, kind="gate", hours=10), _t("W01-2", 1, phase=1, kind="gate", hours=10)]
    assert any("phase 1" in p and "gate" in p for p in check_plan(two_gates, weeks=1))


def test_continuous_phase_needs_no_gate():
    tasks = [_t("W01-1", 1, phase=0, kind="gate", hours=18), _t("W01-2", 1, phase=9, hours=2)]
    assert check_plan(tasks, weeks=1) == []


def test_seed_is_sorted_and_deterministic():
    tasks = load_plan(FIX)
    a = seed(tasks)
    b = seed(list(reversed(tasks)))
    assert a == b
    assert a["version"] == 1
    assert [t["id"] for t in a["tasks"]][:3] == ["W01-1", "W01-2", "W02-3"]
    json.dumps(a)
