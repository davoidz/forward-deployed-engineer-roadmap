# Phase 4 · Project 3: Environmental data agent and MCP server

**Weeks:** 18-22 · **Coach mode:** pairing

## Goal

An MCP server over public French water data (Hub'Eau hydrometry API) and an agent that answers an analyst's questions by calling it, with a person approving anything costly, full traces, and an eval of agent tasks. Deployed on **Microsoft Foundry** with Claude, so the work doubles as AI-103 exam preparation. A standalone repo: themed on your wetland interests, not connected to any private project.

## What it must contain

- An MCP server with tools for stations and observations, with tests (you met this API in kata k08).
- An agent that plans and calls those tools to answer questions like "which stations near X were above their seasonal average last week?".
- Human approval before any costly or irreversible step.
- Tracing for every run (inputs, tool calls, outputs, cost, latency).
- An agent-task eval set and results.
- Deployment on Microsoft Foundry (Claude via Foundry).
- README with metrics and "How AI was used", demo video, write-up in English and French.

## Readings

- [What is an AI Agent?](https://outcomeschool.com/blog/ai-agent)
- [What is an AI Agent Loop?](https://outcomeschool.com/blog/ai-agent-loop)
- [What is a ReAct Agent?](https://outcomeschool.com/blog/react-agent)
- [What is a Plan-and-Execute Agent?](https://outcomeschool.com/blog/plan-and-execute-agent)
- [How do Human-in-the-Loop agents work?](https://outcomeschool.com/blog/human-in-the-loop-agents)
- [How does AI Agent Memory work?](https://outcomeschool.com/blog/ai-agent-memory)
- [What is MCP (Model Context Protocol)?](https://outcomeschool.com/blog/what-is-mcp-model-context-protocol)
- [What are Agent Skills?](https://outcomeschool.com/blog/what-are-agent-skills)
- [What are Multi-Agent Systems?](https://outcomeschool.com/blog/multi-agent-systems)
- [What is Harness Engineering?](https://outcomeschool.com/blog/harness-engineering-in-ai)
- [What is Loop Engineering?](https://outcomeschool.com/blog/what-is-loop-engineering)
- [How does LangGraph work?](https://outcomeschool.com/blog/how-does-langgraph-work)
- [How does Claude Code work?](https://outcomeschool.com/blog/how-does-claude-code-work)
- [How to Evaluate AI Agents?](https://outcomeschool.com/blog/ai-agent-evaluation)
- [What is AI Agent Observability?](https://outcomeschool.com/blog/ai-agent-observability)
- [How do data drift and concept drift differ?](https://outcomeschool.com/blog/data-drift-vs-concept-drift)
- [How does Model Serving work?](https://outcomeschool.com/blog/model-serving)
- [How does an LLM Gateway work?](https://outcomeschool.com/blog/llm-gateway)
- [Hub'Eau hydrometry API](https://hubeau.eaufrance.fr/page/api-hydrometrie)
- [MCP specification and SDKs](https://modelcontextprotocol.io/)
- [Claude in Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-claude)

Anthropic Academy: Introduction to Model Context Protocol, Claude Code 101 *(verify)*.

## Week by week

### Week 18

- [ ] W18-41 | 4h | Project 3: framing; explore the Hub'Eau hydrometry API by hand
- [ ] W18-42 | 3h | Project 3: new public repo; MCP server skeleton
- [ ] W18-43 | 3h | Readings: Step 6, agents, the agent loop, ReAct, human-in-the-loop, MCP | read
- [ ] W18-44 | 2h | Academy badge: Introduction to Model Context Protocol (verify title) | cert
- [ ] W18-45 | 1h | Weekly review with the coach and journal

### Week 19

- [ ] W19-41 | 6h | Project 3: MCP tools for stations and observations, with tests
- [ ] W19-42 | 5h | Project 3: agent that answers analyst questions with tool calls
- [ ] W19-43 | 2h | Readings: Step 7, harness and loop engineering, LangGraph, Claude Code | read
- [ ] W19-44 | 1h | Weekly review with the coach and journal

### Week 20

- [ ] W20-41 | 3h | Project 3: human approval before any costly or irreversible action
- [ ] W20-42 | 4h | Project 3: tracing and observability for every agent run
- [ ] W20-43 | 2h | Academy badge: Claude Code 101 (verify title) | cert
- [ ] W20-44 | 1h | Weekly review with the coach and journal

### Week 21

- [ ] W21-41 | 6h | Project 3: deploy on Microsoft Foundry (Claude via Foundry) | cert
- [ ] W21-42 | 4h | Project 3: agent-task eval set and results
- [ ] W21-43 | 1h | Weekly review with the coach and journal

### Week 22

- [ ] W22-41 | 6h | Project 3: README with metrics and 'How AI was used', demo video, EN+FR write-up
- [ ] W22-42 | 2h | Phase 4 gate: fde-explain-check, publish and pin Project 3 | gate

## Gate

Week 22: `fde-explain-check` on the MCP server and agent loop; repo public and pinned; the Foundry deployment works.

## Done when

You can draw the system on a whiteboard and defend each choice: why MCP, where the approval sits, what you trace, what the evals show.
