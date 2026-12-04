---
name: fde-end
description: End an FDE program session - log hours and done tasks to the tracker, write the journal entry, run plan and leak checks, and commit.
---

# fde-end

1. Ask (if not already clear): hours spent, task ids finished, what he got stuck on.
2. Update the tracker's `fde/progress` document (read it with `db_get`, then `db_write` with `merge` and its `ifVersion`; on a version conflict read again and resend): add an entry to `hours` (`{"date", "hours", "note"}`) and add each finished task id to `done` with today's date. Never set gates here unless `fde-explain-check` passed in this session.
   - If the tracker can't be reached, print a short summary he can tick by hand: date, hours, task ids, gate status.
3. Write `journal/YYYY-MM-DD.md` from the template in `journal/README.md`, including quiz misses and mock results. Keep it public-safe.
4. Run `uv run python -m tools.plan check` and `uv run python -m tools.check_public $(git ls-files -m -o --exclude-standard)`. Fix any problem before committing.
5. Commit his work and the journal entry with a short message. Push only if he asks.
