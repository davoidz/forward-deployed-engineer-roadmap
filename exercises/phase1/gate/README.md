# Phase 1 gate (4 hours, unaided)

This is the exam that ends strict mode. Pass it and the coach may start writing code with you. Until then, it doesn't.

## Rules

- 4 hours, in one or two sittings. Write your start and end times in the journal.
- No AI-written code. No hints from the coach during the 4 hours. Docs and your own earlier katas are allowed; that's what they are for.
- Work in `exercises/phase1/gate/` (your own files next to this README). Run your tests with `uv run pytest exercises/phase1/gate`: this folder's modules are imported before any kata module with the same name.

## The brief

A client sends you a folder of supplier invoices as text files: `sample_docs/`, 10 documents, French and German. They want a tool their staff can run each morning.

Build a command-line tool that:

1. Reads every `.txt` file in a folder.
2. Extracts `invoice_id`, `supplier`, `date` (ISO), `net`, `vat_rate`, `vat`, `gross` from each one with an LLM call (Claude or Mistral; key in an environment variable).
3. Validates each extraction with plain code: required fields present, amounts consistent within 0.01.
4. Stores every invoice in SQLite, with a status `ok` or `needs_review` and the list of problems.
5. Prints a short report: how many processed, how many need review, and why.
6. Running it twice on the same folder must not create duplicates.

## What you hand in

- Your code, with **your own tests** for the parts that don't call the LLM (parsing, validation, storage). Use a fake client like in k10 for the extraction logic.
- A `NOTES.md` (half a page): what you would check with the client before going live, and what the error rate was on these 10 documents.

## How the coach marks it

The coach checks the result against a private checklist, then runs `fde-explain-check` on your code: you explain and change parts of it, without help. Both must pass.
