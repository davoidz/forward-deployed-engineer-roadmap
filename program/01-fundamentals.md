# Phase 1 · Fundamentals

**Weeks:** 2-9 · **Coach mode:** strict (no AI-written code)

## Goal

Write Python unassisted at the level of a junior take-home: files, data, HTTP APIs, SQLite, tests, and calling an LLM API directly. This phase is the critical path of the whole program. Later phases shrink before this one does.

## How a week works

Each week mixes katas (`exercises/phase1/`), reading the official docs, one timed drill on an earlier kata, and a short review with the coach. If a kata takes longer than its time box, that is information, not failure: note it in the journal.

## Readings

Python and tools:

- [The Python Tutorial](https://docs.python.org/3/tutorial/), sections 4-9
- [httpx quickstart](https://www.python-httpx.org/quickstart/)
- [SQLite tutorial (sqlite.org docs)](https://www.sqlite.org/lang.html) and the Python [`sqlite3` docs](https://docs.python.org/3/library/sqlite3.html)
- [pytest: getting started](https://docs.pytest.org/en/stable/getting-started.html)
- Anthropic API docs: [Messages API](https://docs.anthropic.com/en/api/messages), structured outputs, errors

From the original roadmap (Steps 1 and 2, the parts an FDE uses):

- [Why do we split data into train, validation, and test sets?](https://outcomeschool.com/blog/train-validation-test-split)
- [How does a confusion matrix work?](https://outcomeschool.com/blog/confusion-matrix)
- [Precision vs Recall](https://outcomeschool.com/blog/precision-vs-recall)
- [Tokenization in LLMs](https://outcomeschool.com/blog/tokenization-in-llms)
- [What are Embeddings?](https://outcomeschool.com/blog/what-are-embeddings)
- [How does Cosine Similarity work?](https://outcomeschool.com/blog/cosine-similarity)
- [How does Temperature control LLM output?](https://outcomeschool.com/blog/how-does-temperature-control-llm-output)
- [How does the Context Window work?](https://outcomeschool.com/blog/context-window)
- [What is the Lost in the Middle Problem in LLMs?](https://outcomeschool.com/blog/lost-in-the-middle-problem-in-llms)
- [Why Do LLMs Hallucinate?](https://outcomeschool.com/blog/why-do-llms-hallucinate-the-token-level-explanation)
- [What are Small Language Models (SLMs)?](https://outcomeschool.com/blog/small-language-models-slms)
- [What are Large Reasoning Models (LRMs)?](https://outcomeschool.com/blog/large-reasoning-models)
- [What is LLM Routing?](https://outcomeschool.com/blog/llm-routing)
- [How does Prompt Engineering work?](https://outcomeschool.com/blog/prompt-engineering)
- [How does the System Prompt work?](https://outcomeschool.com/blog/system-prompt)

Anthropic Academy: Claude API / Platform course *(verify)*.

## Week by week

### Week 2

- [ ] W02-11 | 6h | Python tutorial sections 4-5 (control flow, data structures) | read
- [ ] W02-12 | 4h | Kata k01_amounts
- [ ] W02-13 | 4h | Kata k02_grouping
- [ ] W02-14 | 3h | Readings: train/validation/test split, confusion matrix, precision vs recall | read
- [ ] W02-15 | 2h | Git basics: branches, commits, a pull request on your own repo
- [ ] W02-16 | 1h | Weekly review with the coach (fde-quiz) and journal

### Week 3

- [ ] W03-11 | 5h | Python tutorial sections 6-8 (modules, input/output, errors) | read
- [ ] W03-12 | 4h | Kata k03_files
- [ ] W03-13 | 5h | Kata k04_validation
- [ ] W03-14 | 3h | Readings: tokenization, embeddings, cosine similarity | read
- [ ] W03-15 | 2h | Timed drill: redo k01 from scratch in 45 min | drill
- [ ] W03-16 | 1h | Weekly review with the coach (fde-quiz) and journal

### Week 4

- [ ] W04-11 | 4h | Kata k05_convert
- [ ] W04-12 | 4h | Python tutorial section 9 (classes) | read
- [ ] W04-13 | 6h | Kata k06_dates
- [ ] W04-14 | 3h | Command line basics: navigating, pipes, environment variables
- [ ] W04-15 | 2h | Timed drill: redo k02 from scratch in 45 min | drill
- [ ] W04-16 | 1h | Weekly review with the coach (fde-quiz) and journal

### Week 5

- [ ] W05-11 | 5h | Kata k07_model
- [ ] W05-12 | 3h | HTTP and APIs: status codes, JSON, the httpx quickstart | read
- [ ] W05-13 | 6h | Kata k08_http
- [ ] W05-14 | 3h | Readings: temperature, context window, lost in the middle, hallucinations | read
- [ ] W05-15 | 2h | Timed drill: redo k04 from scratch in 45 min | drill
- [ ] W05-16 | 1h | Weekly review with the coach (fde-quiz) and journal

### Week 6

- [ ] W06-11 | 5h | SQL basics with SQLite: SELECT, WHERE, GROUP BY, JOIN | read
- [ ] W06-12 | 6h | Kata k09_sqlite
- [ ] W06-13 | 3h | Anthropic API docs: Messages API, structured outputs, errors and retries | read
- [ ] W06-14 | 3h | Academy badge: Claude API / Platform course (verify title) | cert
- [ ] W06-15 | 2h | Timed drill: redo k05 from scratch in 45 min | drill
- [ ] W06-16 | 1h | Weekly review with the coach (fde-quiz) and journal

### Week 7

- [ ] W07-11 | 6h | Kata k10_llm_extract
- [ ] W07-12 | 3h | k10 'Try it for real': write your own Claude client and run it on two gate sample documents
- [ ] W07-13 | 6h | Kata k11_cli
- [ ] W07-14 | 2h | pytest: write three extra tests of your own for k11
- [ ] W07-15 | 2h | Timed drill: redo k06 from scratch in 60 min | drill
- [ ] W07-16 | 1h | Weekly review with the coach (fde-quiz) and journal

### Week 8

- [ ] W08-11 | 5h | Redo your two weakest katas from scratch, unaided
- [ ] W08-12 | 5h | Gate rehearsal: end-to-end on 3 sample documents in 2 hours
- [ ] W08-13 | 3h | Readings: Step 3, choosing the right model (SLMs, reasoning models, routing) | read
- [ ] W08-14 | 2h | Timed drill: redo k09 from scratch in 60 min | drill
- [ ] W08-15 | 1h | Weekly review with the coach (fde-quiz) and journal

### Week 9

- [ ] W09-11 | 1.5h | Run the k00 baseline kata again; compare with week 1
- [ ] W09-12 | 6h | Phase 1 gate: 4-hour unaided build (exercises/phase1/gate), then fde-explain-check | gate
- [ ] W09-13 | 2.5h | Readings: Step 4, prompt engineering and system prompts | read
- [ ] W09-14 | 1h | Weekly review with the coach and journal; update coach mode if the gate passed

## Gate

Week 9: `exercises/phase1/gate/`. A 4-hour unaided build of a CLI that ingests a folder of invoices, extracts fields with an LLM call, validates them, stores them in SQLite and prints a report, with your own tests. Then `fde-explain-check`. Passing switches the coach to **pairing** mode (see `coach/state.md`).

If it doesn't pass: the coach names what was missing, you get one more week of katas targeted at that, and you retake it. Projects continue meanwhile in strict mode.

## Done when

- All katas k01-k11 pass, written by you.
- The Phase 1 gate is passed.
- The k00 baseline in week 9 is clearly faster or more complete than in week 1.
