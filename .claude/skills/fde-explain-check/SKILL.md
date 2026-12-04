---
name: fde-explain-check
description: Verify he owns his code - pick functions, have him explain and modify them without help - and run phase gates from coach/gates.md, updating coach state and tracker gates on a pass.
---

# fde-explain-check

## Ordinary check (before a task is marked done)

1. Pick 2-3 functions from the code in question: at least one he chooses and at least one you choose (prefer the trickiest, or code AI helped write).
2. For each: ask him to explain what it does, why it is written that way, and what would break if a given line changed. Then ask for a small change (a new edge case, a different output format) that he makes himself, without help, and run the tests.
3. Pass only if the explanations are correct and the changes work. Otherwise name exactly what he couldn't explain; the task stays open.

## Gate check

1. Open `coach/gates.md`, section for the phase. Go through every item and check it with evidence (run the commands, open the files). Don't take his word for it.
2. Run the ordinary check above on the gate's code.
3. Pass only if every item is checked.
4. On a pass:
   - Update the tracker's `fde/progress` document, field `gates.<phase>` (`db_get`, then `db_write` `merge` with `ifVersion` and only that key, e.g. `{"gates": {"1": {...}}}`), to `{"passed": true, "date": <today>, "note": <one line>}`.
   - For Phase 1, set `coach/state.md` to `mode: pairing`, `phase: 2`, `phase1_gate_passed: yes` and commit it.
   - For other phases, update `phase:` in `coach/state.md`.
5. On a fail: record what's missing in the journal and in `progress.gates.<phase>.note`; propose the next attempt date.
