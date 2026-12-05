# Phase 3 · Project 2: Public-sector document assistant

**Weeks:** 13-18 · **Coach mode:** pairing

## Goal

A question-answering assistant over public institutional documents (EU, OECD or French public publications with a licence that allows reuse) that cites its sources, says "I don't know" when it should, and resists prompt injection. Plus the decision record a public-sector client would ask for: where it runs and where the data goes.

## What it must contain

- Ingestion and chunking of the corpus, licence noted in the README.
- Hybrid search (BM25 + embeddings) and reranking.
- Mandatory citations; an explicit "I don't know" when sources don't support an answer.
- An eval set of about 40 questions with gold source passages; retrieval and answer metrics.
- Prompt-injection tests and the guardrails that make them pass.
- A one-page hosting and data-residency decision record, including an EU-hosted model option.
- A small deployed web demo, README with metrics and "How AI was used", demo video, write-up in English and French.

## Readings

- [How does RAG work?](https://outcomeschool.com/blog/retrieval-augmented-generation-rag)
- [How does an embedding model work?](https://outcomeschool.com/blog/embedding-model)
- [How does a Vector Database work?](https://outcomeschool.com/blog/how-does-a-vector-database-work)
- [How does Semantic Search work?](https://outcomeschool.com/blog/how-does-semantic-search-work)
- [How does BM25 work?](https://outcomeschool.com/blog/bm25)
- [How does Hybrid Search work?](https://outcomeschool.com/blog/how-does-hybrid-search-work)
- [How does a Reranker work?](https://outcomeschool.com/blog/how-does-a-reranker-work)
- [Chunking Strategies for RAG](https://outcomeschool.com/blog/chunking-strategies-for-rag)
- [How does Contextual Retrieval work?](https://outcomeschool.com/blog/how-does-contextual-retrieval-work)
- [How do Query Rewriting and Multi-Query Retrieval work?](https://outcomeschool.com/blog/how-do-query-rewriting-and-multi-query-retrieval-work)
- [How do you evaluate a RAG system?](https://outcomeschool.com/blog/rag-evaluation)
- [How do LLM Guardrails work?](https://outcomeschool.com/blog/how-do-llm-guardrails-work)
- [What is Prompt Injection in LLMs?](https://outcomeschool.com/blog/prompt-injection-in-llms)
- [What is jailbreaking in LLMs?](https://outcomeschool.com/blog/jailbreaking-in-llms)
- [What is data poisoning in AI?](https://outcomeschool.com/blog/data-poisoning)
- [LLM Inference Optimization](https://outcomeschool.com/blog/llm-inference-optimization)
- [How does Model Quantization work?](https://outcomeschool.com/blog/how-does-model-quantization-work)
- [How does Ollama work?](https://outcomeschool.com/blog/how-does-ollama-work)
- [How does vLLM work?](https://outcomeschool.com/blog/how-does-vllm-work)
- [How does Fine-Tuning work?](https://outcomeschool.com/blog/how-does-fine-tuning-work)
- [What is LoRA?](https://outcomeschool.com/blog/lora-low-rank-adaptation-of-llms)

Anthropic Academy: building with the Claude API *(verify)*.

## Week by week

### Week 13

- [ ] W13-31 | 3h | Project 2: framing; choose a public-sector document corpus and check its licence
- [ ] W13-32 | 6h | Project 2: new public repo; ingestion and chunking
- [ ] W13-33 | 4h | Readings: Step 5, RAG, embedding models, vector databases, chunking | read
- [ ] W13-34 | 1h | Weekly review with the coach and journal

### Week 14

- [ ] W14-31 | 6h | Project 2: hybrid search (BM25 + embeddings)
- [ ] W14-32 | 4h | Project 2: eval set of 40 questions with gold source passages
- [ ] W14-33 | 3h | Readings: Step 5, hybrid search, rerankers, contextual retrieval, query rewriting | read
- [ ] W14-34 | 2h | Academy badge: building with the Claude API (verify title) | cert
- [ ] W14-35 | 1h | Weekly review with the coach and journal

### Week 15

- [ ] W15-31 | 6h | Project 2: reranking, mandatory citations, 'I don't know' when sources are missing
- [ ] W15-32 | 6h | Project 2: retrieval and answer evals
- [ ] W15-33 | 3h | Readings: Step 9, guardrails, prompt injection, jailbreaking, data poisoning | read
- [ ] W15-34 | 1h | Weekly review with the coach and journal

### Week 16

- [ ] W16-31 | 4h | Project 2: prompt-injection tests and guardrails
- [ ] W16-32 | 3h | Project 2: one-page hosting and data-residency decision record (EU-hosted model option)
- [ ] W16-33 | 5h | Project 2: deploy a small web demo
- [ ] W16-34 | 3h | Readings: Step 10 concepts, inference cost and latency, quantization, self-hosting | read
- [ ] W16-35 | 1h | Weekly review with the coach and journal

### Week 17

- [ ] W17-31 | 4h | Project 2: README with metrics and 'How AI was used'
- [ ] W17-32 | 3h | Project 2: 3-minute demo video
- [ ] W17-33 | 3h | Project 2: write-up in English and French
- [ ] W17-34 | 2h | fde-explain-check on retrieval and evaluation code
- [ ] W17-35 | 2h | Readings: Step 11 concepts, when fine-tuning is and isn't the answer | read
- [ ] W17-36 | 1h | Weekly review with the coach and journal

### Week 18

- [ ] W18-31 | 2h | Phase 3 gate: publish and pin Project 2 | gate

## Gate

Week 18: repo public and pinned, demo reachable, decision record in the repo, explain-check (week 17) passed.

## Done when

A public-sector IT security officer could read your decision record and know what they are agreeing to.
