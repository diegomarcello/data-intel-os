---
name: plugin-guide
description: "Use when the user asks what data-intel-os can do, which plugin, skill or command fits a task, or how to start. Read-only."
---

# Plugin Guide

Change nothing.

1. List the installed `ddi-os` skills and commands that you can see in this session.
2. Say whether `claude-docs/PROJECT.md` exists and its `status`.
3. For a task, recommend one command or skill, and the workflow from the table.

| Goal | Start with |
|---|---|
| New project | `/ddi-os-core:ddi-os-kickoff` |
| Predictive model | `ddi-os-modeling:approach-selection` |
| LLM or RAG feature | `ddi-os-genai:rag-spec` |
| Agent that acts | `ddi-os-genai:tool-registry` |
| Production problem | `ddi-os-operations:runbook` |

4. If a plugin that is needed is not installed, give its name and the install command.
