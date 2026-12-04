# FDE Program Hub Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn this fork into the program hub: phase plans, Phase 0–1 katas with tests, coach rules and Claude Code skills, plan tooling, a leak check, and a private tracker page.

**Architecture:** Markdown phase files are the plan; task lines in a strict format are parsed by `tools/plan.py` into `tracker/seed.json`, which seeds a Claude artifact tracker that stores progress. Coach behaviour lives in `CLAUDE.md` + `coach/` + `.claude/skills/fde-*`. Katas are standalone Python modules with pytest tests and `NotImplementedError` stubs.

**Tech Stack:** Python 3.12+, uv, pytest, httpx; Claude artifacts (tracker page with stored data); Claude Code skills.

**Spec:** `docs/superpowers/specs/2026-12-04-fde-program-design.md`

## Global Constraints

- Repo is public: no email addresses, phone numbers, CV content, partner/client names, or job-target lists in any committed file. Private items live only in the tracker's stored data.
- Keep `LICENSE` (Apache-2.0) and credit the original roadmap (Outcome School / Amit Shekhar) in README.
- English for repo text. Mock interviews and customer scenarios are tagged FR / EN / DE.
- Program: 26 weeks, ~20 h/week. Each week's planned hours, summed across all program files, must be 18–22 h.
- Phases (weeks): 0 = W01; 1 = W02–W09; 2 = W08–W13; 3 = W13–W18; 4 = W18–W22; 5 = W22–W26. Continuous: OSS from W10 (target 3 merged PRs), drills weekly from W14, job pipeline from W18.
- Coach mode: `strict` until the Phase 1 gate is passed, then `pairing`. Missing/unreadable state ⇒ `strict`.
- Credentials: Academy badges attached to phases; AI-103 prep W20–W24, exam in W24; Anthropic exams = job-search lever only. Project 3 is the project deployed on Microsoft Foundry.
- Models: Claude primary, Mistral as EU-hosted alternative. API spend < ~€30/month.

## Review Focus

1. **A wrong or ambiguous kata test.** In strict mode he cannot tell a test bug from his own bug. Every kata's tests must pass against a reference solution written in the scratchpad and never committed (Tasks 4–5).
2. **Personal data committed to the public repo.** Use `tools/check_public.py` plus a pre-commit hook. Its test covers emails, FR phone numbers and words from a git-ignored list (Task 3).
3. **Phase files edited later so that week budgets drift.** `tools/plan.py check` runs in `fde-end` and in tests against the real `program/` (Tasks 2, 6).
4. **Locale input in katas:** non-breaking and narrow non-breaking spaces, FR/DE month names, comma decimals. These are pinned in the k01 and k06 tests (Task 4).
5. **Tracker unreachable or storage empty on first load.** The page renders from the seed, and `fde-end` falls back to a printed summary (Tasks 8, 7).

---

### Task 1: Repo skeleton

**Files:**
- Create: `pyproject.toml`, `.gitignore`, `program/reference/original-roadmap.md` (moved from `README.md`, unchanged content), `README.md` (one-line placeholder, final in Task 9)
- Delete: `assets/banner.png`

- [ ] **Step 1:** `git mv README.md program/reference/original-roadmap.md`; `git rm assets/banner.png`; write placeholder `README.md`: `# FDE Program (work in progress)`.
- [ ] **Step 2:** `pyproject.toml`: project `fde-program`, `requires-python = ">=3.12"`, dev deps `pytest>=8`, `httpx>=0.27`; `[tool.pytest.ini_options] testpaths = ["tests"]`, `addopts = "--import-mode=importlib"`. Not a distributable package (`[tool.uv] package = false`).
- [ ] **Step 3:** `.gitignore`: `.venv/`, `__pycache__/`, `.pytest_cache/`, `projects/`, `.private/`.
- [ ] **Step 4:** Run `uv sync && uv run pytest`. Expected: "no tests ran" (exit 5 accepted at this point).
- [ ] **Step 5:** Commit `chore: hub skeleton, move original roadmap to program/reference`.

### Task 2: Plan parser and checker

**Files:**
- Create: `tools/__init__.py`, `tools/plan.py`, `tests/test_plan.py`, `tests/fixtures/program/00-setup.md`, `tests/fixtures/program/01-fundamentals.md`, `tests/fixtures/program/continuous.md`

**Interfaces:**
- Produces:
  - Task line format in program markdown: `- [ ] W02-3 | 3h | Title text | kind`. The kind part is optional and defaults to `task`. Allowed kinds: `task, gate, read, cert, oss, drill, job`. `[x]` is allowed and ignored for state.
  - `@dataclass(frozen=True) class PlanTask: id: str; week: int; phase: int; hours: float; title: str; kind: str`
  - `parse_file(path: Path) -> list[PlanTask]`. The phase comes from the filename prefix `NN-`, and `continuous.md` is phase `9`. Non-task lines are ignored. A line starting `- [ ] W` that doesn't match the format raises `ValueError` naming the file and line number.
  - `load_plan(program_dir: Path) -> list[PlanTask]`, which reads `[0-9][0-9]-*.md` + `continuous.md` (not `reference/`).
  - `check_plan(tasks: list[PlanTask], weeks: int = 26, low: float = 18, high: float = 22) -> list[str]`, which returns human-readable problems. Empty means OK.
  - `seed(tasks) -> dict`, which returns `{"version": 1, "tasks": [asdict(t) ...]}` sorted by (week, id). It is deterministic and has no timestamps.
  - CLI: `uv run python -m tools.plan check [program_dir]` prints the problems and exits 1 if there are any. `uv run python -m tools.plan seed [program_dir]` prints the seed JSON to stdout.

- [ ] **Step 1: Write failing tests** in `tests/test_plan.py`:
  - `test_parse_line_fields`: the fixture line `- [ ] W02-3 | 3h | Parse amounts kata | task` gives `PlanTask("W02-3", 2, 1, 3.0, "Parse amounts kata", "task")` from `01-fundamentals.md`.
  - `test_kind_defaults_to_task` and `test_half_hours`: `1.5h` gives `1.5`.
  - `test_malformed_task_line_raises`: `- [ ] W2-1 | 3h | x` gives `ValueError` with `":"` + line number in the message.
  - `test_unknown_kind_raises`.
  - `test_continuous_is_phase_9`.
  - `test_check_flags_duplicate_ids`, `test_check_flags_week_over_budget` (W01 at 23h gives a problem containing `"W01"` and `"23"`), `test_check_flags_missing_week` (weeks=2, no W02 tasks gives a problem containing `"W02"`), `test_check_requires_one_gate_per_phase_0_to_5` (phase 1 without a gate gives a problem containing `"phase 1"` and `"gate"`; two gates are also flagged).
  - `test_seed_is_sorted_and_deterministic`.
  - Fixture files are tiny (2–3 weeks), and `check_plan` is called with `weeks=` set to match.
- [ ] **Step 2:** Run `uv run pytest tests/test_plan.py -v`. Expected: FAIL (module missing).
- [ ] **Step 3:** Implement `tools/plan.py` per Interfaces. Regex: `^- \[[ x]\] (W(\d{2})-\d+) \| (\d+(?:\.\d+)?)h \| (.+?)(?: \| (\w+))?\s*$`. The gate rule applies only to phases 0–5, and only to phases present among the loaded files.
- [ ] **Step 4:** Run `uv run pytest tests/test_plan.py -v`. Expected: all PASS.
- [ ] **Step 5:** Commit `feat: plan parser and budget checker`.

### Task 3: Public-safety leak check

**Files:**
- Create: `tools/check_public.py`, `tests/test_check_public.py`, `.githooks/pre-commit`

**Interfaces:**
- Produces:
  - `find_leaks(text: str, forbidden: list[str]) -> list[str]`, which returns the matched snippets. It catches emails, except those on `example.com`/`example.org`/`example.net` domains and `noreply@` addresses. It catches FR phone numbers (`+33 6 12 34 56 78`, `06 12 34 56 78`, `06.12.34.56.78`, `0612345678`) and forbidden words, matched case-insensitively on word boundaries. <!-- check-public: ignore -->
  - `load_forbidden(path: Path = Path(".private/forbidden-words.txt")) -> list[str]`, with one word per line and `#` comments. A missing file gives `[]`.
  - CLI `uv run python -m tools.check_public [files...]`. With no files it scans `git diff --cached --name-only --diff-filter=ACM`, skips binary files, prints `path:line: snippet` and exits 1 on any leak.
  - `.githooks/pre-commit` runs that CLI. It's enabled by `git config core.hooksPath .githooks` (documented in `program/00-setup.md`).

- [ ] **Step 1: Write failing tests:** `test_email_detected`, `test_example_and_noreply_emails_allowed`, `test_fr_phone_formats_detected` (all four formats above), `test_invoice_amounts_not_flagged_as_phone` (`"1 234,56 €"`, `"INV-0612345"`), `test_forbidden_word_case_insensitive_word_boundary` (forbidden `["Acme"]` flags `"ACME corp"` but not `"acmeist"`), `test_missing_forbidden_file_is_empty`.
- [ ] **Step 2:** Run `uv run pytest tests/test_check_public.py -v`. Expected: FAIL.
- [ ] **Step 3:** Implement per Interfaces.
- [ ] **Step 4:** Run the tests. Expected: PASS. Then `uv run python -m tools.check_public $(git ls-files)`. Expected: exit 0 (fix any leak found in existing files).
- [ ] **Step 5:** Commit `feat: public-safety leak check and pre-commit hook`.

### Task 4: Katas k00–k05

Each kata is a directory `exercises/phase1/kNN_topic/` with `README.md`, `<module>.py` and `test_<module>.py`.
- `README.md`: the task in plain words, the concepts it trains, 2–4 official doc links (docs.python.org), a time box, and "Rules: strict mode, no AI-written code".
- `<module>.py`: a stub with exact signatures, docstrings and `raise NotImplementedError`.
- `test_<module>.py`: the tests.

Module names are unique across katas. `exercises/phase1/conftest.py` adds every kata directory to `sys.path`. A kata is run with `uv run pytest exercises/phase1/kNN_topic -v`.

**Verification rule for every kata (Review Focus 1):**
1. With the stub, every test fails with `NotImplementedError`, not with an `ImportError` or a collection error.
2. A reference solution written in the scratchpad (never committed) passes every test. Swap it in temporarily via a copy, run the tests, and restore the stub.

**Files:** `exercises/phase1/conftest.py`, `exercises/phase1/README.md` (how to run, how to ask the coach for hints), and the kata directories below.

- [ ] **k00_baseline** (`baseline.py`, 90 min; repeated in W09 and W26)
  - Signature: `report(csv_path: Path) -> dict`.
  - Data file `invoices.csv` has columns `invoice_id,supplier,net,vat_rate,vat,gross`, uses a decimal point, and holds 10 rows `INV-001`…`INV-010`.
  - Three rows are invalid: `INV-003` (vat ≠ net×vat_rate beyond ±0.01), `INV-007` (gross ≠ net+vat beyond ±0.01) and `INV-009` (empty supplier).
  - Test: `report(...) == {"count": 10, "invalid": ["INV-003","INV-007","INV-009"], "total_gross": Decimal(<sum of the 7 valid gross values>)}`.
- [ ] **k01_amounts** (`amounts.py`)
  - Signature: `parse_amount(text: str) -> Decimal`.
  - Cases: `"1 234,56 €"`→`1234.56`; `"1 234,56 €"`→`1234.56`; `"1 234,56"`→`1234.56`; `"1.234,56"`→`1234.56`; `"1,234.56"`→`1234.56`; `"€12"`→`12`; `"12,5"`→`12.5`; `"-3,00"`→`-3.00`.
  - A single separator followed by exactly 3 digits means thousands: `"1,234"`→`1234`, `"1.234"`→`1234`. Otherwise it's a decimal: `"1,23"`→`1.23`.
  - `"abc"`, `""` and `"1,2,3,4"`→`ValueError`.
- [ ] **k02_grouping** (`grouping.py`)
  - `totals_by_supplier(lines: list[dict]) -> dict[str, Decimal]`. Lines carry `supplier` and `gross` (str). Supplier names are stripped; the result's keys are in name order; `[]`→`{}`.
  - `top_suppliers(lines, n: int) -> list[tuple[str, Decimal]]` sorts by descending total, breaking ties by name. `n` larger than the number of suppliers returns all of them.
- [ ] **k03_files** (`scan.py`)
  - Signature: `scan_folder(folder: Path) -> list[dict]`, with items `{"path": str (relative, POSIX), "suffix": str, "size_bytes": int, "lines": int}`.
  - Only `.txt/.json/.csv`, recursive, sorted by path. It skips hidden files and directories. A file without a trailing newline still counts its last line, and an empty file has 0 lines. Tests use `tmp_path`.
- [ ] **k04_validation** (`validation.py`)
  - Signature: `validate_invoice(inv: dict) -> list[str]`, which returns codes in this order: `missing:<field>` for each of `invoice_id, supplier, date, net, vat_rate, gross` that is absent or blank, then `negative_net`, `vat_mismatch`, `gross_mismatch`.
  - Amounts are decimal strings, `vat` is optional (computed as net×vat_rate when absent) and the tolerance is 0.01. A valid invoice gives `[]`.
  - When `net` is missing, only the `missing:` codes are returned.
- [ ] **k05_convert** (`convert.py`)
  - Signature: `csv_to_jsonl(src: Path, dst: Path) -> dict`. It writes valid rows as JSON lines (amounts kept as strings) and returns `{"written": int, "rejected": {invoice_id: [codes]}}`.
  - The README tells him to copy his k04 function in. The tests reuse the k00 CSV, so `written == 7` and there are 3 rejected entries.
- [ ] **Verify** each kata per the rule above. Then commit `feat: phase 1 katas k00-k05`.

### Task 5: Katas k06–k11 and the Phase 1 gate brief

Same structure and verification rule as Task 4.

- [ ] **k06_dates** (`dates.py`)
  - `parse_date(text: str) -> date` handles `"2026-12-04"`, `"04/12/2026"` (day first), `"04.12.2026"`, `"4 décembre 2026"`, `"4. Dezember 2026"`, `"1er mars 2027"`, `"3 März 2027"`, and is case-insensitive. Anything else→`ValueError`.
  - `due_date(invoice_date: date, terms: str) -> date`:
    - `"net 30"`→+30 days.
    - `"30 jours fin de mois"`→the last day of the month of (date+30 days). From 2026-01-15 that gives 2026-02-28.
    - `"à réception"` / `"sofort"`→the same day.
    - Unknown terms→`ValueError`.
- [ ] **k07_model** (`model.py`)
  - `@dataclass class Line: description: str; quantity: Decimal; unit_price: Decimal; vat_rate: Decimal`.
  - `@dataclass class Invoice: invoice_id: str; supplier: str; date: date; lines: list[Line]`, with properties `net`, `vat`, `gross`. Each line amount is rounded to 0.01 with `ROUND_HALF_UP` before summing.
  - `Invoice.from_dict(d: dict) -> Invoice` takes amounts as strings and a date in ISO format.
  - Test lines: (2, 10.005, 0.20), (1, 99.99, 0.055) and (3, 0.333, 0.20). The expected net/vat/gross are computed by the reference solution and written into the test as literals.
- [ ] **k08_http** (`stations.py`)
  - `fetch_stations(client: httpx.Client, department: str) -> list[dict]` calls `GET /api/v1/hydrometrie/referentiel/stations?code_departement=<dep>&size=100` and follows the absolute URL in `next` until it is `null`.
  - The response shape is `{"count": int, "next": str|None, "data": [{"code_station": str, "libelle_station": str, ...}]}`. The function returns `[{"code": ..., "name": ...}]` in API order.
  - On a 5xx it retries up to 3 attempts in total, then raises `ApiError`. A 4xx raises `ApiError` immediately.
  - Tests use `httpx.MockTransport` and make no network calls. They cover two pages, a 503 then 200, three 503s, and a 404.
- [ ] **k09_sqlite** (`store.py`)
  - `init_db(conn: sqlite3.Connection) -> None`.
  - `insert_invoice(conn, inv: dict) -> None` stores amounts as integer cents and raises `DuplicateInvoice` for an existing `invoice_id`.
  - `totals_by_month(conn) -> list[tuple[str, Decimal]]` returns `("YYYY-MM", gross sum)` ascending. Tests use `sqlite3.connect(":memory:")`.
- [ ] **k10_llm_extract** (`extract.py`)
  - `class LLMClient(Protocol): def complete(self, prompt: str) -> str`.
  - `extract_invoice(text: str, client: LLMClient) -> dict` parses JSON from the reply and strips a ```` ```json ```` fence. It requires the keys `invoice_id, supplier, date, gross`.
  - On invalid JSON or missing keys it retries with the error message appended to the prompt, up to 3 attempts in total, and then raises `ExtractionError`.
  - Tests use `FakeClient(replies: list[str])`, which records prompts. Cases: success first time; a fence; bad then good (the second prompt contains the error); three bad attempts→`ExtractionError` (exactly 3 calls).
  - The README has an untested "Try it for real" section in which he writes an Anthropic SDK adapter himself.
- [ ] **k11_cli** (`invoices_cli.py`)
  - `main(argv: list[str]) -> int` built on argparse.
  - `validate <csv>` prints one line per invalid row, `INV-003: vat_mismatch`, and returns 1 if any row is invalid (else 0).
  - `totals <csv> --by supplier|month` prints `key<TAB>amount` lines.
  - Tests use `capsys` and the k00 CSV (with a `date` column added in the k11 copy of the data).
- [ ] **gate/** (`exercises/phase1/gate/README.md` + `sample_docs/`)
  - The brief: in ≤4 h, unaided, build a CLI that ingests a folder of documents, extracts the fields via an LLM call, stores them in SQLite and prints a validation report, with his own tests.
  - Provide 10 synthetic invoice `.txt` files (6 FR, 4 DE). Two have deliberate errors, listed only in `coach/gates.md`, not in the README.
  - No tests are provided; writing them is part of the gate.
- [ ] **Verify** k06–k11 per the rule. Run `uv run python -m tools.check_public $(git ls-files exercises)` and expect exit 0. Commit `feat: phase 1 katas k06-k11 and gate brief`.

### Task 6: Phase files

**Files:** `program/00-setup.md`, `01-fundamentals.md`, `02-project1-documents.md`, `03-project2-public-rag.md`, `04-project3-env-agent.md`, `05-capstone.md`, `continuous.md`, `credentials.md`; Test: `tests/test_program.py`

**Interfaces:** Consumes the Task 2 line format and `load_plan` / `check_plan`.

Each phase file has these sections:
- **Weeks & mode:** the week range and coach mode.
- **Goal**
- **Readings:** links copied from `program/reference/original-roadmap.md` per the spec §7 mapping, plus Academy courses marked `(verify)`.
- **Week by week:** task lines only.
- **Gate:** exactly one `| gate` line plus a prose description.
- **Done when**

Spec §6 is the content source. Tasks that must exist:
- **W01:**
  - toolchain + `git config core.hooksPath .githooks`
  - create `.private/forbidden-words.txt`
  - GitHub profile cleanup
  - API keys (Anthropic, Mistral)
  - k00 baseline
  - verify the Academy course list via the Academy MCP and fix the phase files
  - verify that AI-103 is current and whether Anthropic exams are open to individuals
- **W02–W09:** k01–k11 in order, roughly 1.5 per week; a weekly timed kata `| drill`; Phase 1 readings `| read`; Academy API/Platform badge `| cert`; k00 repeat in W09; Phase 1 gate in W09.
- **W08–W09:** Project 1 tasks limited to strict-mode work: framing, synthetic data, labelling the eval set, and the hand-written check module.
- **Projects 1–3:** the spec's deliverables become tasks: a new non-fork repo, the eval of ≥100 docs (P1), the model comparison table, a README "How AI was used", a 3-min demo, an EN+FR write-up, the explain-check before each "done".
- **P3 (in `04-project3-env-agent.md`):** an MCP server over Hub'Eau hydrometry, the agent with human approval, tracing, an agent eval set, and deployment on Microsoft Foundry (Claude via Foundry), tagged `| cert` where it overlaps AI-103 prep.
- **`credentials.md`:** the spec §6a table as prose plus the AI-103 prep schedule. It has no task lines. The AI-103 prep task lines (W20–W24, exam W24) live in `continuous.md`.
- **`05-capstone.md`:** both branches (real client via partner / simulated client run by the coach), the case study and a 10-min presentation; k00 repeat in W26.
- **`continuous.md`:**
  - OSS `| oss` from W10: find issues W10–W11, then ~2h/week, target 3 merged.
  - Drills `| drill` weekly from W14, alternating system-design / customer mock and rotating FR/EN/DE.
  - Job `| job` from W18: target list (private, in the tracker), applications, one post per finished project, and the interview question "do you certify staff / nominate for Frontier Academy".

- [ ] **Step 1: Write failing test** in `tests/test_program.py`:
  - `test_real_program_passes_check` asserts `check_plan(load_plan(Path("program"))) == []`.
  - `test_required_milestones_present` asserts that tasks exist whose titles contain `"baseline"` in W01, W09 and W26; that there is a `gate` in W09 for phase 1; that a W24 `cert` task's title contains `"AI-103"`; and that phase 4 has a task title containing `"Foundry"`.
- [ ] **Step 2:** Run `uv run pytest tests/test_program.py -v`. Expected: FAIL.
- [ ] **Step 3:** Write the eight files.
- [ ] **Step 4:** Run `uv run pytest -v` (all tests) and `uv run python -m tools.plan check`. Expected: PASS, exit 0.
- [ ] **Step 5:** Commit `feat: program phase files`.

### Task 7: Coach rules, CLAUDE.md and skills

**Files:**
- Create: `coach/state.md`, `coach/rules-common.md`, `coach/rules-strict.md`, `coach/rules-pairing.md`, `coach/gates.md`, `coach/quiz-bank.md`, `coach/mocks/system-design.md`, `coach/mocks/customer-scenarios.md`, `CLAUDE.md`, `.claude/skills/fde-{start,quiz,review,explain-check,mock,end}/SKILL.md`, `journal/README.md` (entry template: date, hours, done, stuck on, next), `tests/test_coach.py`

**Interfaces:**
- `coach/state.md` contains exactly these lines: `mode: strict`, `phase: 0`, `phase1_gate_passed: no`. Only `fde-explain-check` / `fde-end` change it, and only after the coach verifies a gate.
- Produces: tracker record names for Task 8 to implement. The skills refer to them, and Task 8 must use the same names: `progress` (`{"start": "YYYY-MM-DD" (Monday of W01), "done": {task_id: "YYYY-MM-DD"}, "gates": {"0".."5": {"passed": bool, "date": str, "note": str}}, "hours": [{"date": str, "hours": float, "note": str}]}`) and `private` (`{"targets": [...], "applications": [...], "notes": str}`).

Content requirements:
- **`CLAUDE.md`:**
  1. At session start, read `coach/state.md` (if missing or malformed, use strict), `coach/rules-common.md` and the rules file for the current mode.
  2. The rules govern learning work in `exercises/` and `projects/`. Program maintenance (`program/`, `coach/`, `tools/`, `tracker/`, `.claude/`) is exempt when he asks for it explicitly.
  3. Project repos are cloned under `projects/` (git-ignored).
  4. Never commit personal data; run `tools.check_public`.
  5. Lists the skills.
  6. The Academy MCP is the course source when it is connected; otherwise use URLs from the phase files.
- **`rules-common.md`:** short, direct, no cheerleading; challenge vague scope the way a customer would; correct mistakes plainly; answer in the language he writes in.
- **`rules-strict.md`:** no solution code for exercises or project code. The hint ladder:
  1. concept
  2. where in the docs
  3. pseudocode, only on explicit request
  4. never the full solution

  Allowed: write tests, review, explain errors, quiz. If he asks for the solution, refuse once with a reason and offer the next rung of the ladder.
- **`rules-pairing.md`:** may write code with him. Before marking a task done, run `fde-explain-check`. Each project keeps at least one module he writes unassisted. The README needs a "How AI was used" section.
- **`gates.md`:** a checklist per phase 0–5, including the gate sample-doc errors from Task 5.
- **`quiz-bank.md`:** ≥10 Q&A per phase, tagged `P0`–`P5`.
- **Mocks:**
  - ≥6 system-design prompts.
  - ≥6 customer scenarios, each with a language tag, a public brief, hidden facts revealed only when asked, and a success rubric. At least 2 FR, 2 DE and 2 EN; at least 2 public-sector scenarios and 1 environmental one.
- **Skills** (frontmatter `name`, `description`):
  - `fde-start`: read the tracker `progress` record (artifacts db tools). If that's unavailable, say so and use the phase files. State the week/phase, open tasks and gate status, and propose today's tasks for the hours he states. If a gate is overdue, say so and propose cuts: later phases shrink before Phase 1 is shortened (spec §9).
  - `fde-quiz`: 5 questions from past phases, weighted to earlier misses noted in the journal.
  - `fde-review`: review the current diff against the current mode's rules.
  - `fde-explain-check`: pick 2–3 functions from the diff/module; he explains and modifies them without help. Pass/fail with reasons. For a gate, follow `coach/gates.md` and, on a pass, update `coach/state.md` (Phase 1 gate → `mode: pairing`) and the tracker `gates`.
  - `fde-mock`: arg `design|customer [fr|de|en]`. Run the mock, then score it against the rubric.
  - `fde-end`:
    1. Log the hours and the done tasks to the tracker. If that's unavailable, print a summary for manual ticking.
    2. Write `journal/YYYY-MM-DD.md`.
    3. Run `tools.plan check` and `tools.check_public`.
    4. Commit.
- [ ] **Step 1: Write failing tests** in `tests/test_coach.py`:
  - `test_state_file_format` (three keys; mode in {strict, pairing}).
  - `test_each_skill_has_frontmatter` (name matches the directory, description non-empty).
  - `test_quiz_bank_has_10_per_phase`.
  - `test_customer_scenarios_language_mix` (counts tags `[FR]`, `[DE]`, `[EN]` ≥2 each).
- [ ] **Step 2:** Run `uv run pytest tests/test_coach.py -v`. Expected: FAIL.
- [ ] **Step 3:** Write the files.
- [ ] **Step 4:** Run `uv run pytest -v` and `uv run python -m tools.check_public $(git ls-files)`. Expected: PASS, exit 0.
- [ ] **Step 5:** Commit `feat: coach rules, CLAUDE.md, fde skills`.

### Task 8: Tracker page

**Files:** `tracker/index.html`, `tracker/seed.json` (generated)

**Interfaces:** Consumes `uv run python -m tools.plan seed` and the record names `progress` / `private` from Task 7.

- [ ] **Step 1:** Before writing, call the artifacts `guide` with `intent: "other"`, then topics `pages` and `design`, then `describe_capabilities`, and follow their rules for stored data. If stored data works differently from "named records", map `progress`/`private` onto it and update the two skill files to match.
- [ ] **Step 2:** `uv run python -m tools.plan seed > tracker/seed.json`. The page inlines this seed at build time and does not fetch it.
- [ ] **Step 3:** Build `tracker/index.html`, mobile-first:
  - current week (computed from `progress.start`; if unset, the page asks for it on first open), the phase, and this week's tasks with checkboxes (write to `progress.done`)
  - hours logged vs. planned per week
  - gate status, read-only on the page (only the coach sets gates)
  - a private section: targets, applications, notes
  - With empty storage it renders from the seed without errors (Review Focus 5).
- [ ] **Step 4:** Publish with `publish_files` (title "FDE Program Tracker", icon "checklist"). Verify: tick one task on the page (via a Playwright run against the published URL, or by writing `progress` with the db tools and reloading), then read it back with the db tools. Expected: the ticked task id appears in `progress.done`.
- [ ] **Step 5:** Commit `feat: tracker page source and seed` (the source contains no private data). Add the tracker URL to `program/00-setup.md`.

### Task 9: README and final verification

**Files:** Modify `README.md`

- [ ] **Step 1:** Write `README.md`:
  - what this is: a personal 26-week FDE program, project-driven
  - the phase table (weeks, focus, deliverable, gate)
  - how a session works (`fde-start` → work → `fde-end`)
  - the coach modes
  - the repo layout
  - credentials summary
  - links to the spec and to `program/`
  - credit: "Built on the [Forward Deployed Engineer Roadmap](https://github.com/amitshekhariitbhu/forward-deployed-engineer-roadmap) by Amit Shekhar / Outcome School (Apache-2.0); original kept in `program/reference/`."
- [ ] **Step 2:** Run `uv run pytest -v`, `uv run python -m tools.plan check` and `uv run python -m tools.check_public $(git ls-files)`. Expected: all pass, exit 0. Also run each kata directory: `uv run pytest exercises/phase1/<kata>` should fail only with `NotImplementedError`.
- [ ] **Step 3:** Commit `docs: program README`, then push `git push -u origin claude/awesome-planck-kamv1k`.
