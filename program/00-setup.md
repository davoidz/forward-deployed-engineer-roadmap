# Phase 0 · Setup and baseline

**Weeks:** 1 · **Coach mode:** strict

## Goal

A working toolchain, a clean public profile, and an honest measurement of where you start.

## Readings

- [AI Engineering Explained: LLM, RAG, MCP, Agent, Fine-Tuning, Quantization](https://www.youtube.com/watch?v=lnfWvX66FUk) (video, Step 0)
- [What is Generative AI?](https://outcomeschool.com/blog/what-is-generative-ai)
- [How does an LLM work?](https://outcomeschool.com/blog/large-language-model-llm)
- [The Python Tutorial](https://docs.python.org/3/tutorial/), sections 1-3
- [uv documentation](https://docs.astral.sh/uv/)
- Anthropic Academy: connect the MCP (`claude mcp add --transport http claude-academy https://academy.claude.com/mcp`) and browse the catalogue. The course titles in later phases are marked *(verify)* until you have checked them.

## Week by week

### Week 1

- [ ] W01-1 | 3h | Install the toolchain: uv, git, VS Code; clone this repo; `uv sync`; `git config core.hooksPath .githooks`
- [ ] W01-2 | 1h | In the tracker, list the names the leak check must block (partner, client, personal); the coach copies them to the git-ignored `.private/forbidden-words.txt`
- [ ] W01-3 | 2h | GitHub profile cleanup: archive or unpin irrelevant forks, write a short profile README
- [ ] W01-4 | 1h | Create Anthropic and Mistral API keys; make one API call each by following their quickstarts
- [ ] W01-5 | 1.5h | Run the k00 baseline kata (90 min, unaided) and record time and result in the journal
- [ ] W01-6 | 2h | Connect the Anthropic Academy MCP; verify the course list in every phase file and fix it | cert
- [ ] W01-7 | 1h | Verify that AI-103 is the current Azure AI developer exam and whether Anthropic exams are open to individuals
- [ ] W01-8 | 1h | Open the tracker: set the start date, add private notes
- [ ] W01-9 | 4h | Read the official Python tutorial, sections 1-3 | read
- [ ] W01-10 | 3h | Watch the Step 0 video; read 'What is Generative AI?' and 'How does an LLM work?' | read
- [ ] W01-11 | 0.5h | Phase 0 gate: coach confirms toolchain, hook and recorded baseline | gate

## Tracker

- Page: https://claude.ai/artifact/R2oAxtonxVTUzoR2ip1WSW (private to you; slug `c29b86a6-f0a9-4672-8af5-88c05f77d5ab`).
- Storage: the page's database, readable and writable by the owner only. Two documents:
  - `fde/progress`: `{"start": "YYYY-MM-DD", "done": {"W01-1": "YYYY-MM-DD"}, "gates": {"0": {"passed": true, "date": "YYYY-MM-DD", "note": "..."}}, "hours": {"<unique id>": {"date": "YYYY-MM-DD", "hours": 2.5, "note": "..."}}}`. A `done` or `hours` value of `null` means unticked or deleted.
  - `fde/private`: `{"targets": ["..."], "applications": [{"date", "org", "role", "status"}], "notes": "...", "forbidden": ["names the leak check blocks"]}`
- The coach reads and writes these with the artifact database tools (`db_get`, `db_write` with `merge` and `ifVersion`), sending only the keys that change. Gates are written only by the coach; the page never writes them.
- The page inlines the plan. After changing any file in `program/`, run `uv run python -m tools.build_tracker` and republish `tracker/index.html`.

## Gate

The coach checks that `uv run pytest` runs, that the pre-commit hook is active (`git config core.hooksPath` prints `.githooks`), that `.private/forbidden-words.txt` exists, and that the baseline result is in the journal.

## Done when

- You can open a session with `fde-start` and close it with `fde-end`.
- The baseline time and score are recorded. Don't worry if it's bad: it's a starting line, not a grade.
