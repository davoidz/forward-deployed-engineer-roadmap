---
name: fde-end
description: End an FDE program session - log hours and done tasks to the tracker, write the journal entry, run plan and leak checks, and commit.
---

# fde-end

1. Ask (if not already clear): hours spent, task ids finished, what he got stuck on.
2. Update the tracker's `fde/progress` document: read it with `db_get`, then one `db_write` with `op: "merge"`, its `ifVersion`, and only the new keys, for example `{"done": {"W02-3": "2026-12-08"}, "hours": {"s20261208a": {"date": "2026-12-08", "hours": 3, "note": "k01"}}}`. `hours` and `done` are maps: a merge adds keys and keeps the others. Never send a whole `hours`, `done` or `gates` map, and never `gates` at all here. On a version conflict, read again and resend.
   - If the tracker can't be reached, print a short summary he can tick by hand: date, hours, task ids, gate status.
3. Write `journal/YYYY-MM-DD.md` from the template in `journal/README.md`, including quiz misses and mock results. Keep it public-safe.
4. Run `uv run python -m tools.plan check` and `uv run python -m tools.check_public $(git ls-files -m -o --exclude-standard)`. For each portfolio repo changed this session, also run `(cd projects/<repo> && uv run --project ../.. python ../../tools/check_public.py $(git ls-files -m -o --exclude-standard))`. If the check warns that the word list is missing, recreate it (see `fde-start`) before committing. Fix any problem before committing.
5. Commit his work and the journal entry with a short message. Push only if he asks.
