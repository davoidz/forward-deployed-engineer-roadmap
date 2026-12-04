from pathlib import Path

from tools.plan import check_plan, load_plan

PROGRAM = Path(__file__).parent.parent / "program"


def _tasks():
    return load_plan(PROGRAM)


def test_real_program_passes_check():
    assert check_plan(_tasks()) == []


def test_all_program_files_exist():
    names = {p.name for p in PROGRAM.glob("*.md")}
    assert {
        "00-setup.md", "01-fundamentals.md", "02-project1-documents.md", "03-project2-public-rag.md",
        "04-project3-env-agent.md", "05-capstone.md", "continuous.md", "credentials.md",
    } <= names


def test_baseline_repeated_in_weeks_1_9_26():
    for week in (1, 9, 26):
        assert any(t.week == week and "baseline" in t.title.lower() for t in _tasks()), week


def test_phase1_gate_in_week_9():
    assert any(t.week == 9 and t.phase == 1 and t.kind == "gate" for t in _tasks())


def test_ai103_exam_in_week_24():
    assert any(t.week == 24 and t.kind == "cert" and "AI-103" in t.title for t in _tasks())


def test_project3_deploys_on_foundry():
    assert any(t.phase == 4 and "Foundry" in t.title for t in _tasks())


def test_phases_stay_in_their_weeks():
    windows = {0: (1, 1), 1: (2, 9), 2: (8, 13), 3: (13, 18), 4: (18, 22), 5: (22, 26)}
    for t in _tasks():
        if t.phase in windows:
            lo, hi = windows[t.phase]
            assert lo <= t.week <= hi, t


def test_continuous_tracks_start_on_time():
    tasks = _tasks()
    assert min(t.week for t in tasks if t.kind == "oss") == 10
    assert min(t.week for t in tasks if t.kind == "drill" and t.phase == 9) == 14
    assert min(t.week for t in tasks if t.kind == "job") == 18


def test_credentials_has_no_task_lines():
    text = (PROGRAM / "credentials.md").read_text(encoding="utf-8")
    assert "- [ ] W" not in text
