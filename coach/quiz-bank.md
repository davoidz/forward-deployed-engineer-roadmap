# Quiz bank

Used by fde-quiz. Ask the question only; compare his answer with the expected one; mark misses in the journal so they come back. Add questions as you go.

Format: `- **[Pn]** Question → expected answer`

## Phase 0

- **[P0]** What does `uv sync` do? → Creates or updates the project's virtual environment so it matches `pyproject.toml` and `uv.lock`.
- **[P0]** Why does this repo have a pre-commit hook? → To stop personal data reaching a public repo; it runs `tools.check_public` on staged files.
- **[P0]** Where does private information (job targets, client notes) go? → The tracker's private section, never a committed file.
- **[P0]** What is an API key, and where must it never be? → A secret that identifies and bills you; never in code or a committed file; use an environment variable.
- **[P0]** What is the difference between a fork and a new repository for your GitHub profile? → Commits to forks don't count toward your contribution graph; portfolio projects must be new repos.
- **[P0]** Name the six words from Step 0. → LLM, RAG, MCP, agent, fine-tuning, quantization.
- **[P0]** In one sentence, what does an FDE do that an AI engineer usually doesn't? → Makes the product work inside one customer's real systems and data, and brings what they learn back to the product team.
- **[P0]** What is `git commit` versus `git push`? → Commit records a snapshot locally; push sends commits to the remote (GitHub).
- **[P0]** Why measure a baseline in week 1? → To see real progress later (weeks 9 and 26) instead of guessing.
- **[P0]** What does strict mode mean for the coach? → No AI-written solution code: hints, reviews, tests and quizzes only.

## Phase 1

- **[P1]** Why use `Decimal` and not `float` for money? → Floats can't represent most decimal fractions exactly (0.1 + 0.2 ≠ 0.3); `Decimal` is exact.
- **[P1]** What does `dict.get(key, default)` do? → Returns the value for key, or default if the key is absent, without raising `KeyError`.
- **[P1]** What is the difference between a list and a tuple? → A list is mutable; a tuple is immutable (and can be a dict key).
- **[P1]** What does `with open(...) as f:` guarantee? → The file is closed when the block ends, even if an exception happens.
- **[P1]** What is an HTTP 4xx versus 5xx? → 4xx: the client's request is wrong (don't retry blindly); 5xx: the server failed (retrying can help).
- **[P1]** Why use `?` placeholders in SQL? → Values are passed separately from the query, which prevents SQL injection and quoting bugs.
- **[P1]** Why store money as integer cents in SQLite? → Integers are exact; SQLite has no decimal type.
- **[P1]** What does a test that you never saw fail prove? → Nothing: it might not test what you think.
- **[P1]** In k10, why limit retries to 3? → To bound cost and latency; after that a person must look.
- **[P1]** What does `ROUND_HALF_UP` do with 2.345 to two places? → 2.35.
- **[P1]** What is a token? → The unit an LLM reads and writes: a word, part of a word or a symbol; prices and context limits are counted in tokens.
- **[P1]** What is precision versus recall? → Precision: of what I flagged, how much was right. Recall: of what was really there, how much I flagged.

## Phase 2

- **[P2]** Why put deterministic checks around an LLM step? → The model is right most of the time but not always; cheap code catches its errors before they reach the client's systems.
- **[P2]** What is structured output? → Constraining or instructing the model to return data in a fixed schema (JSON) that code can validate.
- **[P2]** Why freeze the eval set before improving prompts? → So every change is measured on the same cases; otherwise improvements can't be compared.
- **[P2]** What three numbers summarise Project 1 for a client? → Share handled without a person, error rate, cost per document.
- **[P2]** Why log every human correction? → Repeated corrections point to a root cause (a missing rule, a bad template) and become new tests.
- **[P2]** When would you choose a small model over a large one? → When it meets the quality bar on the eval set and is cheaper or faster, or must run on-premise.
- **[P2]** What is prompt caching useful for? → Reusing a long, unchanging prompt prefix across calls to cut cost and latency.
- **[P2]** What is in-context learning? → Giving the model examples in the prompt so it follows the pattern without retraining.
- **[P2]** A client says "the AI must be 100 % accurate". What do you answer? → No step is; we measure the error rate on their real cases and design the checks and human review so errors don't leave the line.
- **[P2]** What goes in "How AI was used"? → Which parts AI drafted, which you wrote, and how you verified them.

## Phase 3

- **[P3]** What problem does RAG solve? → Answering from the client's own, current documents, which the model was not trained on, with sources.
- **[P3]** What does BM25 catch that embeddings miss? → Exact terms: codes, names, rare words.
- **[P3]** What does a reranker do? → Re-scores the top retrieved passages with a stronger model so the best ones go into the prompt.
- **[P3]** Why chunk documents? → Retrieval works on passages that fit the context and match one idea; whole documents dilute relevance.
- **[P3]** How do you evaluate retrieval separately from answers? → Check whether the gold passages are in the top-k (recall@k) before judging the answer.
- **[P3]** What is prompt injection? → Text in the input (for example a document) that tries to override the system's instructions.
- **[P3]** Name one defence against prompt injection in RAG. → Treat retrieved text as data, separate it clearly from instructions, limit what the model can do with tools, test with attack documents.
- **[P3]** Why say "I don't know"? → A confident wrong answer costs more trust than an honest gap.
- **[P3]** What does a data-residency decision record answer? → Where the model runs, where data is sent and stored, under which law, and the alternatives considered.
- **[P3]** When is fine-tuning the right call instead of RAG? → For style, format or behaviour that prompting can't fix, not for adding facts that change.
- **[P3]** What is quantization? → Storing model weights with fewer bits to cut memory and cost, at some quality loss.

## Phase 4

- **[P4]** What is MCP? → An open protocol that lets AI applications use tools and data sources through a standard server interface.
- **[P4]** What is the agent loop? → Model decides → calls a tool → reads the result → decides again, until it answers or stops.
- **[P4]** Where should a human approval step sit? → Before any costly or irreversible action, with the proposed action and its reason shown.
- **[P4]** What do you trace in an agent run? → Inputs, each tool call and result, model outputs, tokens, cost, latency, errors.
- **[P4]** How do you evaluate an agent? → On a set of tasks with known good outcomes: task success, tool-call correctness, steps, cost.
- **[P4]** Why fix the process sequence in code instead of letting the agent decide everything? → Predictability: variation in the path is variation in the result.
- **[P4]** What is ReAct? → Interleaving reasoning and tool actions in a loop.
- **[P4]** Why deploy on Microsoft Foundry for Project 3? → Many FR/DACH enterprise and public-sector clients run on Azure; it also prepares AI-103.
- **[P4]** What is the risk of giving an agent too many tools? → Worse tool choice, more cost, larger attack surface.
- **[P4]** What is concept drift? → The relation between inputs and the right answer changes over time, so a once-good system degrades.

## Phase 5

- **[P5]** What three things must be true before a diagnostic starts? → Budget holder involved, one specific process named, sample data accessible.
- **[P5]** What is a legitimate diagnostic result besides "automate this"? → "Fix the process first", or "don't automate".
- **[P5]** What goes in a handover document? → How to run, monitor and update the system; known limits; who to call.
- **[P5]** How do you present freed hours to a client's staff? → As capacity moved to better work, not job cuts.
- **[P5]** Why run the first weeks of a pilot with 100 % human review? → Nothing wrong reaches operations while the error rate is still being measured.
- **[P5]** What makes a case study credible? → A real problem, a measured before and after, honest limits.
- **[P5]** What do you anonymise in a public case study? → Client name, people, identifiable data and numbers that reveal them.
- **[P5]** How do you open a 10-minute capstone presentation? → The client's problem and the measured result, in the first minute.
- **[P5]** An interviewer asks "what would you do differently?". What makes a good answer? → A specific decision, why it was wrong, what you learned, what you'd do now.
- **[P5]** What is the first question to ask a vague customer request? → What outcome they want and how they will know it worked.
