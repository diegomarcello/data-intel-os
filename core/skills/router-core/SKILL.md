---
name: router-core
description: "Use when a machine learning or intelligent-solution request needs routing to the right ddi-os plugin or agent."
---

# Router

1. If `claude-docs/PROJECT.md` is missing or not `confirmed`, run `project-kickoff` first.
2. Read `claude-docs/PROJECT.md`.
3. Route the request:

| Need | Use |
|---|---|
| Create or update project documents | `project-kickoff` |
| Explain what is available | `plugin-guide` |
| Problem framing, requirements, user flows and architecture decisions. | `ddi-os-discovery:router-discovery` |
| Data contracts, pipelines, data quality and privacy. | `ddi-os-data:router-data` |
| Rules, machine learning and deep learning experiments. | `ddi-os-modeling:router-modeling` |
| LLM, RAG, agents, tools and guardrails. | `ddi-os-genai:router-genai` |
| APIs, events, inference and delivery. | `ddi-os-serving:router-serving` |
| SLOs, runbooks, drift, fallback and threat models. | `ddi-os-operations:router-operations` |
| Evaluate, red team, model card, system card. | `ddi-os-quality:router-quality` |

4. If no row fits, or the plugin is not installed, say so. Then help directly.
