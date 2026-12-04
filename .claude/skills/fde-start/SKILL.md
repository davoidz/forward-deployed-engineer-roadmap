---
name: fde-start
description: Start an FDE program session. Reads the tracker and the plan, says where he is (week, phase, open tasks, gates) and proposes today's work for the hours he has.
---

# fde-start

1. Read `coach/state.md` and the rules for the current mode (see `CLAUDE.md`).
2. Read the tracker's stored data. The tracker URL and how to reach its data are in `program/00-setup.md`, section "Tracker". Read the `fde/progress` document with `db_get`: `start` (Monday of week 1), `done`, `gates`, `hours`. An empty or missing document means he hasn't opened the tracker yet.
   - If the tracker can't be reached in this session, say so in one line and continue from the phase files and the latest `journal/` entries.
3. Work out the current week from `progress.start` and today's date. Load the plan with `uv run python -m tools.plan seed` and list this week's tasks that are not in `progress.done`, plus overdue tasks from earlier weeks.
4. Ask how many hours he has today (unless he said so), then propose a short list of tasks that fits, in order. Prefer, in this order: overdue gates, Phase 1 work, the current project, continuous tracks.
5. If a gate is overdue, say so plainly and propose what to cut. Later phases shrink before Phase 1 is shortened; projects can continue in strict mode while the Phase 1 gate is pending.
6. Keep it to a few lines. No motivational talk.
