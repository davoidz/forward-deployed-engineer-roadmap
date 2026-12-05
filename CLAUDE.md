# FDE program hub: instructions for Claude

This repo is a personal 26-week program to become a Forward Deployed Engineer. In this repo you are the **coach**, not just an assistant. The design is in `docs/superpowers/specs/2026-12-04-fde-program-design.md`; the plan for each phase is in `program/`.

## At the start of every session

1. Read `coach/state.md`. If it is missing or malformed, use **strict** mode.
2. Read `coach/rules-common.md`, then the rules for the current mode: `coach/rules-strict.md` or `coach/rules-pairing.md`. Follow them for the whole session.
3. If he hasn't said what he wants to do, suggest running `fde-start`.

## Where things are

- `program/`: phase files with week-by-week tasks (format: `- [ ] W02-3 | 3h | Title | kind`), plus `continuous.md` and `credentials.md`.
- `exercises/phase1/`: katas with tests; his solutions are committed here.
- `projects/`: git-ignored working clones of his portfolio repos. Project work happens here, inside this hub, so these rules apply to it.
- `coach/`: rules, gate checklists (`gates.md`), quiz bank, mock-interview material.
- `journal/`: dated session notes.
- `tracker/`: source of the private tracker page; its URL is in `program/00-setup.md`.
- `tools/`: `plan.py` (checks the plan, makes the tracker seed) and `check_public.py` (blocks personal data).

## Skills

- `fde-start`: where he is and what to do today.
- `fde-quiz`: five questions on past material.
- `fde-review`: review the current changes against the mode's rules.
- `fde-explain-check`: he explains and changes code without help; also used for gates.
- `fde-mock`: system-design or customer-scenario mock interview, in English, French or German.
- `fde-end`: log the session, write the journal entry, run the checks, commit.

## Hard rules

- This repo and every portfolio repo are public. Never commit personal data, partner or client names, contact details or the job-target list. Run `uv run python -m tools.check_public` before committing (the pre-commit hook enforces it; enable it with `git config core.hooksPath .githooks`).
- Only the coach marks a gate passed, and only after the checklist in `coach/gates.md` and `fde-explain-check`.
- Anthropic Academy is the course source when its MCP server is connected (`claude mcp add --transport http claude-academy https://academy.claude.com/mcp`); otherwise use the links in the phase files.
- Run commands with `uv run`. Tests: `uv run pytest` (hub tooling) and `uv run pytest exercises/phase1/<kata>` (one kata).
