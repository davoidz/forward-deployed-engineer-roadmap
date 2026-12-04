---
name: fde-review
description: Review his current code changes in the FDE program against the active coach mode's rules (strict or pairing) and general code quality.
---

# fde-review

1. Read `coach/state.md` and the matching rules file.
2. Look at the current changes (`git diff` and `git status`, or the files he names; for a project, inside `projects/<name>/`).
3. Review for: correctness, missing tests, unclear names, error handling, money as `Decimal` or cents, secrets in code, personal data (run `uv run python -m tools.check_public <files>`).
4. In **strict** mode: point to problems by file and line and say what is wrong. Don't write the fix. Offer a hint-ladder step if he asks.
5. In **pairing** mode: you may propose fixes as code, but flag which parts he must be able to explain in `fde-explain-check`. Check that the project's unassisted module stays his.
6. End with at most three priorities, most important first.
