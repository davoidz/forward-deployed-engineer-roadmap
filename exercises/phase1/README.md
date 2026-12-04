# Phase 1 katas

Small, timed exercises. Each one trains a few Python skills on the kind of data an FDE meets: invoices, dates, amounts in French and German formats, files, APIs, databases, LLM replies.

## How to work a kata

1. Read the kata's `README.md`. Start the timer.
2. Open the module file (for example `k01_amounts/amounts.py`). The function signatures and docstrings are there; the bodies raise `NotImplementedError`. Replace them with your code.
3. Run the tests for that kata only:

   ```bash
   uv run pytest exercises/phase1/k01_amounts -v
   ```

4. When all tests pass, commit your solution. Note your time in the journal.

## Rules (strict mode)

- No AI-written code. Claude may explain a concept, point you to the right part of the docs, review your code, or give pseudocode if you ask for it explicitly. It will not write the solution.
- Do not change the tests. If you think a test is wrong, ask the coach to check it.
- Docs are allowed and encouraged: https://docs.python.org/3/

## Order

| Kata | Topic | Time box |
|---|---|---|
| k00_baseline | Everything at once: your starting point (repeated in W09 and W26) | 90 min |
| k01_amounts | Strings, numbers, `Decimal` | 60 min |
| k02_grouping | Lists, dicts, sorting | 60 min |
| k03_files | Files and folders with `pathlib` | 60 min |
| k04_validation | Conditions, error lists, tolerances | 75 min |
| k05_convert | CSV in, JSON lines out | 60 min |
| k06_dates | Dates in FR/DE formats, payment terms | 90 min |
| k07_model | Dataclasses and properties | 75 min |
| k08_http | Calling a paginated API, retries | 90 min |
| k09_sqlite | SQL with SQLite | 90 min |
| k10_llm_extract | Parsing and validating LLM output, retries | 90 min |
| k11_cli | A command-line tool with `argparse` | 90 min |
| gate | The Phase 1 gate: a small end-to-end tool, unaided, in 4 h | 4 h |
