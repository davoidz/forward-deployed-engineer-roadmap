# FDE Program

A personal 26-week program, about 20 hours a week, to become a Forward Deployed Engineer: the engineer who makes AI work inside one customer's real systems and data. It is project-driven. Each phase ends in a public portfolio repository and a gate that must be passed before the next phase starts.

This repository is the hub: the plan, the exercises, the coach rules and the journal. Each portfolio project lives in its own public repository.

## Phases

| Phase | Weeks | Focus | Deliverable | Gate |
|---|---|---|---|---|
| 0 · Setup and baseline | 1 | Toolchain, public profile, starting measurement | Working setup; baseline kata time and score in the journal | Toolchain, hook and baseline checked |
| 1 · Fundamentals | 2-9 | Python, data, HTTP, SQLite and a first LLM call, through 12 katas | Katas solved in `exercises/phase1/` | Gate project built unaided in 4 hours; explain-check |
| 2 · Project 1 | 8-13 | Back-office documents: FR/DE supplier invoices and order confirmations | Extraction line with plain-code checks, a human queue and measured quality | Eval on 100+ documents, 3-model comparison; explain-check |
| 3 · Project 2 | 13-18 | Public-sector document assistant (RAG) | Cited answers, "I don't know", injection tests, data-residency decision record | Retrieval and answer evals, injection tests; explain-check |
| 4 · Project 3 | 18-22 | Environmental data agent and MCP server over public water data | MCP server, agent with approval step and traces, deployed on Microsoft Foundry | Agent-task evals, live Foundry deployment; explain-check |
| 5 · Capstone | 22-26 | One full engagement: discovery, diagnostic, pilot, evaluation, handover | Case study and a 10-minute presentation | Presentation to the coach as a hiring panel; explain-check |

Continuous tracks run alongside: open-source contributions from week 10, interview drills from week 14, job search from week 18. The weekly tasks are in [`program/`](program/), in the format `- [ ] W02-3 | 3h | Title | kind`.

## How a session works

Sessions run in Claude Code inside this repository. `CLAUDE.md` makes Claude act as the coach.

1. `fde-start`: where you are (week, phase, open and overdue tasks, gates) and what to do with the hours you have today.
2. Do the work. Use `fde-quiz`, `fde-review`, `fde-explain-check` and `fde-mock` as needed.
3. `fde-end`: log hours and finished tasks to the tracker, write the journal entry, run the checks, commit.

Progress is kept in a private tracker page (link and storage details in [`program/00-setup.md`](program/00-setup.md#tracker)). Its source is in `tracker/`; rebuild it with `uv run python -m tools.build_tracker` after changing the plan.

## Coach modes

- **Strict** (Phases 0-1): the coach writes no solution code. Hints, reviews, tests and quizzes only.
- **Pairing** (after the Phase 1 gate): the coach can write code with you, but every piece you commit must be one you can explain and change without help. Each project keeps one core module you write unassisted.

Only the coach marks a gate passed, after the checklist in [`coach/gates.md`](coach/gates.md) and an explain-check. The current mode is in `coach/state.md`.

## Credentials

- Anthropic Academy course badges, attached to the phase that uses them.
- Microsoft Azure AI App and Agent Developer Associate (AI-103), exam in week 24, prepared alongside Project 3 on Microsoft Foundry.
- Anthropic's certification exams and the Frontier Academy are not open to individuals; they become questions to ask employers.

Details and reasons in [`program/credentials.md`](program/credentials.md).

## Layout

```
program/      phase files, continuous tracks, credentials; original roadmap in reference/
exercises/    Phase 1 katas with tests
coach/        coach rules, gate checklists, quiz bank, mock interviews
journal/      dated session notes
tracker/      tracker page source and plan seed
tools/        plan.py (checks the plan), check_public.py (blocks personal data), build_tracker.py
projects/     git-ignored working clones of the portfolio repos
docs/         design spec and implementation plan
```

## Setup

```bash
uv sync
```

```bash
git config core.hooksPath .githooks
```

```bash
uv run pytest
```

The repository is public. The pre-commit hook runs `tools.check_public`, which blocks email addresses, phone numbers and any word listed in the git-ignored `.private/forbidden-words.txt`.

## Design

- Spec: [`docs/superpowers/specs/2026-12-04-fde-program-design.md`](docs/superpowers/specs/2026-12-04-fde-program-design.md)
- Plan: [`docs/superpowers/plans/2026-12-04-fde-program.md`](docs/superpowers/plans/2026-12-04-fde-program.md)

## Credit

Built on the [Forward Deployed Engineer Roadmap](https://github.com/amitshekhariitbhu/forward-deployed-engineer-roadmap) by Amit Shekhar / Outcome School (Apache-2.0); original kept in `program/reference/`.
