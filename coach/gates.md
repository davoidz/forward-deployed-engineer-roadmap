# Gate checklists (coach only)

The coach marks a gate passed only when every item is checked. Record the result with fde-end (tracker `gates`) and, for Phase 1, update `coach/state.md`.

## Phase 0 · Setup (week 1)

- [ ] `uv run pytest` runs green.
- [ ] `git config core.hooksPath` prints `.githooks`.
- [ ] `.private/forbidden-words.txt` exists and is not tracked by git.
- [ ] The k00 baseline result (time, tests passing) is in the journal.

## Phase 1 · Fundamentals (week 9)

The 4-hour unaided build in `exercises/phase1/gate/`.

- [ ] Built within 4 hours, start and end time in the journal, no AI-written code (ask him; check the journal).
- [ ] Reads all 10 files in `sample_docs/`.
- [ ] Uses an LLM call for extraction; API key from an environment variable, not in code.
- [ ] Flags exactly the two deliberate errors as `needs_review`:
  - `facture-03.txt`: TVA 18,00 € on 80,00 € HT at 20 % (should be 16,00 €): VAT mismatch.
  - `rechnung-02.txt`: Gesamtbetrag 521,30 € but 430,50 + 81,80 = 512,30 €: gross mismatch.
  - (If the LLM misreads another document, flagging it is acceptable as long as NOTES.md explains it.)
- [ ] Stores results in SQLite; a second run creates no duplicates.
- [ ] His own tests exist and pass for parsing, validation and storage, with a fake LLM client.
- [ ] NOTES.md: what to check with the client before going live; the observed error rate.
- [ ] fde-explain-check passed on two functions of his choosing and one of the coach's choosing.

Pass → set `mode: pairing`, `phase: 2`, `phase1_gate_passed: yes` in `coach/state.md`.

## Phase 2 · Project 1 (week 13)

- [ ] Public, non-fork repo, pinned on the profile.
- [ ] Eval on ≥100 labelled documents; per-field accuracy, error rate, review share in the README.
- [ ] Model comparison table (accuracy, cost per document, latency) for 3 models.
- [ ] Review queue and correction log exist and are demonstrated.
- [ ] The unassisted module is named in the README; "How AI was used" section present.
- [ ] Demo video and EN + FR write-up linked.
- [ ] fde-explain-check passed on extraction, checks and eval code.

## Phase 3 · Project 2 (week 18)

- [ ] Public repo, pinned; corpus licence stated.
- [ ] Hybrid search + reranking; every answer cites sources; "I don't know" demonstrated.
- [ ] Eval set (~40 questions with gold passages); retrieval and answer metrics in the README.
- [ ] Prompt-injection tests exist and pass.
- [ ] Hosting and data-residency decision record present.
- [ ] Demo reachable; video and EN + FR write-up linked.
- [ ] fde-explain-check passed (week 17).

## Phase 4 · Project 3 (week 22)

- [ ] Public repo, pinned.
- [ ] MCP server with tested tools over Hub'Eau.
- [ ] Agent with human approval before costly or irreversible actions.
- [ ] Traces for every run (inputs, tool calls, outputs, cost, latency).
- [ ] Agent-task eval set and results in the README.
- [ ] Deployed on Microsoft Foundry and demonstrated.
- [ ] fde-explain-check passed on the MCP server and agent loop.

## Phase 5 · Capstone (week 26)

- [ ] Discovery notes, diagnostic, pilot, eval report, handover document all exist (private where the client is real).
- [ ] Public case study, anonymised if the client is real (check_public clean).
- [ ] 10-minute presentation given to the coach acting as a hiring panel; questions answered.
- [ ] fde-explain-check passed on the pilot code.
