# AI system-design mocks

Used by `fde-mock design [fr|de|en]`. The coach acts as the interviewer: gives the prompt, answers clarifying questions with reasonable assumptions, pushes on weak spots, and scores at the end against "A strong answer covers". 45 minutes.

## 1 · Invoice processing at scale

**Prompt:** A logistics group receives 10,000 supplier invoices a day in 6 languages, as PDFs and scans. Design a system that extracts the data into their ERP with an error rate the finance team will accept.

**A strong answer covers:** clarifying volumes, formats and the acceptable error rate first; OCR/VLM choice; structured extraction; deterministic checks against purchase orders; human review queue; eval set and per-field metrics; idempotency and retries; cost per document; monitoring and drift; data location.

## 2 · Regulatory assistant with data residency

**Prompt:** A public agency wants staff to ask questions over 200,000 pages of regulations and internal circulars. Nothing may leave the EU. Design it.

**A strong answer covers:** corpus and update frequency; chunking and metadata; hybrid search and reranking; citations and "I don't know"; access control per document; EU-hosted or self-hosted model options with cost and quality trade-offs; eval set with gold passages; prompt-injection risks from documents; logging and audit.

## 3 · IT helpdesk agent with tools

**Prompt:** A company wants an agent that resolves common IT tickets (password resets, access requests, software installs) by acting in their systems.

**A strong answer covers:** which actions are allowed automatically and which need approval; tool design (MCP or API), least privilege; identity verification; the agent loop and stopping conditions; tracing; task-success evals; fallback to a person; abuse and social-engineering risks.

## 4 · Multilingual email triage with an SLA

**Prompt:** A European insurer gets 50,000 customer emails a week in French, German and English. Each must reach the right team within 15 minutes, and urgent claims within 2.

**A strong answer covers:** classification approach (rules + small model + LLM for hard cases); routing confidence and human fallback; latency budget; batching versus streaming; per-class precision and recall, especially for urgent claims; cost per email; handling personal and health data.

## 5 · The LLM bill doubled

**Prompt:** A client's AI features went from €20k to €40k a month in LLM costs in one quarter, and latency got worse. You have two weeks. What do you do?

**A strong answer covers:** measuring before changing (cost per feature, per call, token breakdown); prompt caching; trimming context; model routing to smaller models with an eval to protect quality; batching; semantic caching; rate limits and budgets in an LLM gateway; reporting the savings.

## 6 · Agent observability for a client

**Prompt:** A client runs five internal agents built by different teams. Incidents happen and nobody can explain why an agent did what it did. Design the observability they need.

**A strong answer covers:** traces and spans per run (inputs, tool calls, outputs, tokens, cost, latency); correlation IDs; storing prompts and versions; sampling and privacy (redaction); dashboards and alerts; offline evals on captured traces; replaying incidents; ownership and retention.

## 7 · Contract comparison for a legal team

**Prompt:** A legal team wants to compare incoming supplier contracts against their standard terms and flag deviations before a lawyer reviews them.

**A strong answer covers:** clause segmentation; comparison approach (retrieval of the matching standard clause, then LLM comparison); structured output of deviations with severity; the lawyer as the decision maker; eval on past reviewed contracts; confidentiality and hosting; explaining limits to non-technical users.
