# Phase 2 · Project 1: Back-office document line

**Weeks:** 8-13 · **Coach mode:** strict until the Phase 1 gate passes, then pairing

## Goal

A public repo that shows you can take a messy back-office process (supplier invoices and order confirmations, FR and DE) and automate one step of it with measured quality. One AI step, plain-code checks around it, a person for anything that fails a check.

## What it must contain

- LLM extraction with structured output.
- Deterministic checks (totals, VAT, required fields): the module you write unaided.
- A review queue for anything that fails a check, and a log of every correction.
- An eval on **at least 100 labelled documents**: per-field accuracy, error rate, share sent to review.
- A comparison of 3 models (Claude, Mistral, one small model) on accuracy, cost per document and latency.
- README: the client problem, the metrics table, how to run it, and a "How AI was used" section that says honestly which parts AI wrote.
- A 3-minute demo video and a short write-up in English and French.

## Readings

- [How does OCR with Deep Learning work?](https://outcomeschool.com/blog/optical-character-recognition-ocr)
- [How does a Vision-Language Model (VLM) work?](https://outcomeschool.com/blog/vision-language-model-vlm)
- [How does In-Context Learning work?](https://outcomeschool.com/blog/in-context-learning)
- [How does Chain-of-Thought (CoT) Prompting work?](https://outcomeschool.com/blog/how-does-chain-of-thought-prompting-work)
- [How does Prompt Chaining work?](https://outcomeschool.com/blog/how-does-prompt-chaining-work)
- [What is Context Engineering?](https://outcomeschool.com/blog/context-engineering)
- [How does Prompt Caching work?](https://outcomeschool.com/blog/how-does-prompt-caching-work)
- [How does Function Calling work in LLMs?](https://outcomeschool.com/blog/how-does-function-calling-work-in-llms)
- [How does Constrained Decoding work?](https://outcomeschool.com/blog/constrained-decoding)
- [What is LLM Evaluation?](https://outcomeschool.com/blog/llm-evaluation)
- [What is LLM as a Judge?](https://outcomeschool.com/blog/llm-as-a-judge)

Anthropic Academy: AI Fluency *(verify)*.

## Week by week

### Week 8

- [ ] W08-21 | 1h | Project 1: create the public repo `invoice-line` (not a fork), README skeleton
- [ ] W08-22 | 3h | Project 1: one-page framing: the client problem, the success metric, what 'done' means

### Week 9

- [ ] W09-21 | 5h | Project 1 (strict mode): generate 100+ synthetic FR/DE invoices with known ground truth
- [ ] W09-22 | 4h | Project 1 (strict mode): write the deterministic check module yourself (totals, VAT, required fields)

### Week 10

- [ ] W10-21 | 4h | Project 1: label the eval set and freeze it
- [ ] W10-22 | 6h | Project 1: LLM extraction with structured output
- [ ] W10-23 | 4h | Project 1: review queue for anything that fails a check; log every correction
- [ ] W10-24 | 3h | Readings: Step 8, LLM evaluation and LLM-as-a-judge | read
- [ ] W10-25 | 1h | Weekly review with the coach and journal

### Week 11

- [ ] W11-21 | 6h | Project 1: eval harness: per-field accuracy, error rate, share of items sent to review
- [ ] W11-22 | 5h | Project 1: compare 3 models (Claude, Mistral, one small model) on accuracy, cost, latency
- [ ] W11-23 | 2h | Academy badge: AI Fluency (verify title) | cert
- [ ] W11-24 | 2h | Readings: Step 4, context engineering, prompt chaining, prompt caching | read
- [ ] W11-25 | 2h | fde-explain-check on the extraction and eval code
- [ ] W11-26 | 1h | Weekly review with the coach and journal

### Week 12

- [ ] W12-21 | 5h | Project 1: improve prompt and context; every change measured on the frozen eval set
- [ ] W12-22 | 4h | Project 1: README with the metrics table and a 'How AI was used' section
- [ ] W12-23 | 3h | Project 1: 3-minute demo video
- [ ] W12-24 | 3h | Project 1: write-up in English and French
- [ ] W12-25 | 2h | Readings: Step 6, function calling and constrained decoding | read
- [ ] W12-26 | 1h | Weekly review with the coach and journal

### Week 13

- [ ] W13-21 | 3h | Phase 2 gate: fde-explain-check on Project 1, publish and pin the repo | gate

## Gate

Week 13: `fde-explain-check` on the extraction, checks and eval code; the repo is public, pinned, and its README shows real numbers.

## Done when

You can say, in one sentence, what share of documents the line handles without a person, at what error rate, and what it costs per document.
