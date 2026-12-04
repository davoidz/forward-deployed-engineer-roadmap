import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
COACH = ROOT / "coach"
SKILLS = ROOT / ".claude" / "skills"
EXPECTED_SKILLS = {"fde-start", "fde-quiz", "fde-review", "fde-explain-check", "fde-mock", "fde-end"}


def test_state_file_format():
    lines = [l for l in (COACH / "state.md").read_text(encoding="utf-8").splitlines() if ":" in l and not l.startswith("#")]
    state = dict(l.split(":", 1) for l in lines)
    state = {k.strip(): v.strip() for k, v in state.items()}
    assert set(state) == {"mode", "phase", "phase1_gate_passed"}
    assert state["mode"] in {"strict", "pairing"}
    assert state["phase1_gate_passed"] in {"yes", "no"}
    assert (state["mode"] == "pairing") == (state["phase1_gate_passed"] == "yes")


def test_all_skills_present():
    assert {p.name for p in SKILLS.iterdir() if p.is_dir()} == EXPECTED_SKILLS


def test_each_skill_has_frontmatter():
    for name in EXPECTED_SKILLS:
        text = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        assert m, name
        front = dict(line.split(":", 1) for line in m.group(1).splitlines() if ":" in line)
        assert front["name"].strip() == name
        assert len(front["description"].strip()) > 20


def test_quiz_bank_has_10_per_phase():
    text = (COACH / "quiz-bank.md").read_text(encoding="utf-8")
    for p in range(6):
        assert len(re.findall(rf"^- \*\*\[P{p}\]\*\*", text, re.M)) >= 10, p


def test_customer_scenarios_language_mix():
    text = (COACH / "mocks" / "customer-scenarios.md").read_text(encoding="utf-8")
    headings = re.findall(r"^## .*$", text, re.M)
    assert len(headings) >= 6
    for tag in ("[FR]", "[DE]", "[EN]"):
        assert sum(tag in h for h in headings) >= 2, tag
    assert sum("public sector" in h.lower() for h in headings) >= 2
    assert sum("environment" in h.lower() for h in headings) >= 1
    for section in ("Public brief", "Hidden facts", "Success rubric"):
        assert text.count(section) >= 6, section


def test_system_design_prompts():
    text = (COACH / "mocks" / "system-design.md").read_text(encoding="utf-8")
    assert len(re.findall(r"^## ", text, re.M)) >= 6


def test_gates_cover_phases_and_sample_doc_errors():
    text = (COACH / "gates.md").read_text(encoding="utf-8")
    for p in range(6):
        assert f"Phase {p}" in text
    assert "facture-03.txt" in text and "rechnung-02.txt" in text


def test_claude_md_points_to_rules():
    text = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    for ref in ("coach/state.md", "coach/rules-common.md", "coach/rules-strict.md", "coach/rules-pairing.md", "check_public"):
        assert ref in text
    for name in EXPECTED_SKILLS:
        assert name in text
