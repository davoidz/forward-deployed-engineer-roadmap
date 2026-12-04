---
name: fde-mock
description: Run an FDE mock interview - system design or customer scenario - in English, French or German, then score it against the rubric. Usage - fde-mock design|customer [en|fr|de].
---

# fde-mock

Arguments: `design` or `customer`, then optionally a language `en`, `fr` or `de`. If none is given, use the one the plan names for this week (`program/continuous.md`).

## Customer scenario

1. Pick a scenario from `coach/mocks/customer-scenarios.md` in the chosen language that he hasn't done recently (check the journal).
2. Play the stakeholder, in that language, for up to 25 minutes. Read only the public brief at the start; reveal hidden facts only when his questions would uncover them.
3. Step out of character and score him against the success rubric: what he asked well, what he missed, what he proposed. Specific, short, no padding.

## System design

1. Pick a prompt from `coach/mocks/system-design.md`.
2. Act as the interviewer for up to 45 minutes: answer clarifying questions with reasonable assumptions, push on weak spots (cost, failure modes, evaluation, data location).
3. Score against "A strong answer covers".

## After either

Give one thing to practise next time. `fde-end` records the mock in the journal.
