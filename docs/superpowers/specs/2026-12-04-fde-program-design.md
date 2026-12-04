# FDE Program — Design

Date: 2026-12-04 · Status: draft for approval

## 1. Intent

Turn this fork of a generic FDE reading list into a personal, project-driven, 6-month program whose output is **employability as a Forward Deployed Engineer** in Europe, evidenced by a public GitHub of finished, measured projects.

The learner learns best through projects. The original roadmap is ~180 links and no practice; reading it end to end would produce knowledge without evidence. In this program, reading is attached to projects and never stands alone.

## 2. Learner profile (what the design is built around)

- Career changer: background in music, European sales/marketing, teaching, and ~2 years as a post-production data technician (backup/archive, ingest automation). No CS degree, no SWE job history.
- Strong on the "customer" half of FDE: discovery, scoping, specs, pitching, governance (GDPR, EU AI Act), lean process thinking. Has drafted a lean + AI consulting offer (diagnostic → pilot → run, measured error rates, human checkpoints).
- Builds extensively *through* Claude Code; **can write very little code unassisted**. This is the critical path.
- Trilingual FR / EN / DE.
- Time: ~20 h/week for 26 weeks (~520 h).
- Target markets: Paris/France, DACH, EU remote.
- Domains of interest: back-office documents, public sector / NGO, environment (wetland / geodata work in an existing project).

## 3. Goals, non-goals, anti-goals

**Goals (by week 26)**
1. Writes Python unassisted at the level of a junior take-home: small CLI / API with SQLite, tests, git, own debugging.
2. Three public portfolio projects + one capstone case study, each with a README that states the customer problem, the measured result (eval numbers, cost, latency), and how AI assistance was used.
3. At least 3 merged pull requests to open-source projects he actually used.
4. Practised interview loop: unassisted coding drills, AI system design mocks, customer-scenario mocks (in FR, EN and DE).
5. Applying to target roles from week 18, Anthropic partners/customers first (they can nominate hires into Anthropic's Frontier Academy FDE residency).

**Non-goals**
- Deep ML theory, training models, fine-tuning in practice, inference-engine internals. Covered conceptually only.
- Voice agents (original Step 13). Optional reading, no project.
- US frontier-lab FDE roles as the primary target (applied to opportunistically).

**Anti-goals (failure even if "done")**
- Projects that Claude built and he cannot explain or modify alone.
- A reading/course binge: checking off links and videos without shipped artifacts.
- Generic demo projects with no measured result ("yet another RAG chatbot").
- Personal or client data in public repos.

## 4. Constraints

- GitHub: commits to forks don't count toward the contribution graph. Portfolio projects must be **new, non-fork repos**.
- This hub repo is a fork of a public repo, so it **cannot be made private**. It stays public: nothing personal (contact details, CV, partner names, client material, job-target list) goes in it. Private material lives in the tracker page.
- The original roadmap is Apache-2.0 (Outcome School). Keep LICENSE and credit; links to its blogs are fine.
- Cloud sessions here cannot currently reach academy.claude.com; the coach must work without the Academy MCP and use course URLs as fallback.
- Models: Claude (Anthropic API) as primary; Mistral as the EU-hosted alternative where data residency matters (fits the target market). Small budget: API spend expected under ~€30/month.

## 5. Approaches considered

| | Structure | Trade-off |
|---|---|---|
| A | Everything (program + projects) in this repo | Simplest; reads as a course, contributions don't count, projects can't be pinned |
| **B (chosen)** | **This repo = program hub; each project = its own public non-fork repo** | Portfolio is clean and pinnable; coach rules must be carried into each project repo |
| C | New hub repo, this fork kept as reference | Cleanest, but the learner asked to build on this repo |

Picked B by the learner.

## 6. Program structure

26 weeks, ~20 h/week. Phases overlap by design. Each phase ends with a **gate**: a concrete check the coach verifies before the tracker marks the phase done. Default weekly split: ~12 h build/learn, ~3 h reading/courses, ~2 h drills, ~2 h write-up/publishing, ~1 h review with the coach.

### Phase 0 — Setup & baseline (week 1)
- Python toolchain (uv), git, editor, GitHub profile cleanup (unpin/archive irrelevant forks, profile README).
- Anthropic + Mistral API keys; first API call by hand.
- **Baseline test**: a recorded 90-minute unassisted exercise (read a CSV of invoices, validate totals, write a report). Repeated at weeks 9 and 26 to measure progress.
- Gate: toolchain works; baseline recorded in the journal.

### Phase 1 — Fundamentals, no AI-written code (weeks 2–9)
Python core (types, control flow, functions, files, errors, modules, classes lightly), JSON/CSV, HTTP APIs (httpx), SQLite/SQL, pytest, git branching/PRs, CLI/Linux basics, calling LLM APIs directly (no frameworks), structured output.
- All exercises are FDE-flavoured (documents, validation, APIs, small reports), written as katas with tests in `exercises/`.
- Weekly timed unassisted kata.
- Reading: roadmap Steps 0–2 (selected), Academy: Claude Platform 101 / API courses.
- Gate: builds unaided, in ≤4 h, a CLI that ingests a folder of documents → extracts fields via an LLM call → stores in SQLite → prints a validation report, with tests. Coach reviews; he explains every part.

### Phase 2 — Project 1: Back-office document line (weeks 8–13)
Supplier invoices / order confirmations (FR + DE). LLM extraction with structured output, deterministic checks (totals, VAT, required fields), a human review queue for anything failing a check, logging of corrections, and an **eval on ≥100 labelled documents**. Compare 2–3 models on accuracy, cost and latency.
- Data: synthetic invoices he generates (ground truth known) + a public dataset where licensing allows.
- Reading: Steps 3, 4, 8.
- Weeks 8–9 overlap with Phase 1 and stay in **strict mode** (see §8): problem framing, synthetic data generation, labelling the eval set, and his unassisted core module (the deterministic checks).
- Deliverable: public repo, README with the metrics table, a 3-minute demo video, short write-up (EN + FR).

### Phase 3 — Project 2: Public-sector document assistant (weeks 13–18)
RAG over public institutional documents (e.g. EU / OECD / French public publications with permissive licences). Hybrid search + reranking, mandatory citations, "I don't know" behaviour, retrieval and answer evals, prompt-injection tests, and a one-page **hosting/data-residency decision record** (EU-hosted model option). Deployed as a small web demo.
- Reading: Steps 5, 9, 10 (concepts only for inference engines).

### Phase 4 — Project 3: Environmental data agent + MCP server (weeks 18–22)
An MCP server over a public environmental data API (e.g. French water/hydrology open data), plus an agent that answers analyst questions with tool calls, human approval for anything costly, tracing/observability, and an agent-task eval set. **Standalone repo**, themed on his existing wetland work but not plugged into that codebase (it is private and shared with collaborators).
- Reading: Steps 6, 7, 12.

### Phase 5 — Capstone engagement (weeks 22–26)
A full FDE engagement, end to end, using his lean + AI method: discovery notes → diagnostic (value-stream view, success metric) → pilot → eval report → handover doc.
- **If a real client process becomes available** through his consulting partner: run it as the capstone; publish an anonymised case study only.
- **Otherwise**: a simulated client. The coach plays the stakeholder (in FR or DE), with a realistic messy brief and dataset; deliverables are the same.
- Gate: case study published; he can present it in 10 minutes.

### Continuous tracks
- **Open source (from week 10)**: issues/PRs to libraries used in the projects (docs, bug fixes, examples). Target 3 merged.
- **Interview drills (from week 14)**: weekly one unassisted coding drill; alternating AI system-design mock and customer-scenario mock, run by the coach, rotating FR/EN/DE.
- **Job pipeline (from week 18)**: target list (private, in the tracker), Anthropic partners first; one public post per finished project; applications tracked.
- **Credentials**: see §6a.

### 6a. Credentials track

Credentials are a screening signal for a career changer (CV filters, recruiters, partner firms that must show certified staff). They do not replace the portfolio. Budget: ~70 h of the 520 h total, never at the expense of a phase gate.

| Credential | When | Cost | Why | Status |
|---|---|---|---|---|
| Anthropic Academy course badges (API/Platform, MCP, Claude Code, AI Fluency, agent skills) | Attached to the phase that uses them, ~1–3 h each | Free | Shows Claude-specific fluency; mapped to work he is doing anyway | Available to individuals |
| **Microsoft Azure AI App and Agent Developer Associate (AI-103)** | Weeks 20–24 | ~€150, check | Azure dominates French/DACH enterprise and public sector; Claude runs in Microsoft Foundry, so one project is deployed there and doubles as exam prep | Replaced AI-102 (retired 30 June 2026); verify in Phase 0 |
| Anthropic certification exams (e.g. Claude Certified Developer – Foundations, ~$125) | When employed | Usually paid by employer | Strongest Claude signal | Per third-party sources, **only staff of Claude Partner Network firms can register**. Not reachable as an individual; used as a job-search lever: ask partner employers whether they certify staff and nominate for the Frontier Academy |

Rejected: Python entry certificates (PCEP/PCAP; the Phase 1 gate project is a stronger signal), AWS AI Practitioner (foundational, low signal; reconsider only if target employers are AWS-heavy), AWS Generative AI Developer Professional (professional level; too much prep for the time budget).

Consequence for projects: **Project 2 or Project 3 is deployed on Microsoft Foundry** (Claude via Azure), so exam prep and portfolio work overlap. The builder chooses which, based on cost and fit.

## 7. Mapping to the original roadmap

| Original step | Where it's used | Depth |
|---|---|---|
| 0–2 | Phase 1 | Selected reading |
| 1 (classic ML) | Phase 1 | Only eval-related: train/test split, precision/recall, confusion matrix |
| 3, 4, 8 | Phase 2 | Full |
| 5, 9, 10 | Phase 3 | Full for 5 & 9; concepts for 10 |
| 6, 7, 12 | Phase 4 | Full |
| 11 | Phase 3 decision record | Concepts only ("when fine-tuning is/isn't the answer") |
| 13 | — | Optional |
| 14 | Continuous drills | Full |

Each phase file lists its readings as: roadmap blog links, the matching Anthropic Academy courses, and primary docs.

## 8. The coach

The coach is Claude Code operating under rules that live in this repo, active **only in FDE program sessions** (this hub and the project repos), not elsewhere.

**Which mode applies** is decided by the **Phase 1 gate**, not by calendar week or repo: strict until the gate is passed, pairing after. If the gate slips, projects continue in strict mode (slower, but no code he can't own), and later phases shrink per §9.

**Rules by mode**
- **Strict (until Phase 1 gate):** Claude writes no solution code. It may: explain concepts, give a hint ladder (concept → where to look in docs → pseudocode on request; never the full solution), write test cases for exercises, review his code, and quiz him.
- **Pairing (after Phase 1 gate):** Claude may write code with him. Before any task is marked done, the coach runs an **explain check**: picks functions from the diff and asks him to explain and modify them without help. Each project has at least one core module he writes unassisted, labelled as such in the README. Each README has an honest "How AI was used" section.
- Always: challenge vague scope like a customer would; no cheerleading; short answers.

**Session commands (Claude Code skills in the hub)**
- `start` — read the tracker, state where he is, propose today's tasks within the time he has.
- `quiz` — short spaced-repetition quiz on past material.
- `review` — code review against the current phase rules.
- `explain-check` — the gate described above.
- `mock` — system-design or customer-scenario mock interview, language selectable.
- `end` — log hours and completed tasks to the tracker, write a dated journal entry.

**Content source:** Anthropic Academy MCP when connected; course URLs otherwise. The builder lists the publicly known Academy courses per phase (e.g. Claude Platform 101, Claude Code 101, Introduction to Model Context Protocol, AI Fluency) marked "to verify"; a Phase 0 task is to confirm the list through the Academy MCP from his own session and fix the phase files.

**Where sessions run.** All FDE sessions are opened **in the hub**. Project repos are cloned into `projects/<name>/` inside the hub (git-ignored), so the hub's CLAUDE.md and skills apply while he works on project code, and the coach stays inactive everywhere else. Portfolio repos contain **no coach files**, only their normal README with a "How AI was used" section. In cloud sessions the hub and the current project repo are both attached to the session.

Primary surfaces: the Claude desktop app and claude.ai cloud sessions (his current habit), where the artifacts tools that read/write the tracker are available. If a session has no access to the tracker, `end` prints a short summary (hours, tasks done, gate status) for him to tick manually on the page.

## 9. The tracker

A private web page (Claude artifact with its own stored data), usable from his phone.
- Shows: current week and phase, this week's tasks with checkboxes, hours logged vs. plan, gate status, project status, and private lists (job targets, applications, partner/client notes).
- He ticks tasks on the page; the coach reads and writes the same data in `start` / `end`. **Gates are marked passed only by the coach** (after `explain-check` or the gate exercise); he can tick everything else. **The tracker is the single source of truth for progress**; the repo holds the plan and the public work.
- Plan slippage: if a gate isn't passed, the tracker shows the slip and the coach proposes what to cut (later phases shrink before Phase 1 is shortened).

## 10. Hub repo layout

```
README.md                  program overview; credit + link to the original roadmap
LICENSE                    kept (Apache-2.0)
CLAUDE.md                  coach rules entry point
program/
  00-setup.md … 05-capstone.md   per phase: goals, week-by-week tasks, readings, gate
  continuous.md            open source, drills, job pipeline
  reference/original-roadmap.md  the original 14-step list, unchanged, for reference
exercises/phase1/          katas with tests (his solutions committed here)
projects/                  git-ignored; working clones of the portfolio repos
coach/                     rule files per phase, quiz bank, mock-interview scenarios
.claude/skills/            start, quiz, review, explain-check, mock, end
journal/                   dated weekly entries (public-safe)
docs/superpowers/specs/    this document
```
The original banner image is removed.

## 11. Decided vs. left to the builder

**Decided:** credentials track (§6a); structure B; sessions always opened in the hub with project repos cloned inside; mode switch on the Phase 1 gate; gates marked by the coach only; Project 3 standalone; 6 phases and gates above; three project domains; phased coach strictness; tracker as single source of truth; Claude + Mistral as model pair; public hub with no personal data.

**Left to the builder:**
- Exact week-by-week task lists inside each phase.
- Exact kata set and quiz bank.
- Choice of public datasets and APIs per project (respecting licences).
- Tracker page visual design and data schema.
- Wording of skills and rule files.
