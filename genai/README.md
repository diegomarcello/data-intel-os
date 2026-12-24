# Genai

LLM, RAG, agents, tools and guardrails.

Plugin: `ddi-os-genai` · Status: beta.

Needs `ddi-os-core`, and a `claude-docs/PROJECT.md` that you confirmed.

## Install

```
/plugin marketplace add diegomarcello/data-intel-os
/plugin install ddi-os-genai@data-intel-os
```

Details: [installation guide](https://github.com/diegomarcello/data-intel-os/blob/main/INSTALLATION.md).

## Agents

- `ddi-os-agent-designer`: Use to design agents: tools, human approval, limits and guardrails.
- `ddi-os-prompt-engineer`: Use to write and test prompts and set model parameters.
- `ddi-os-rag-engineer`: Use to design and build retrieval augmented generation.

## Skills

- `agent-limits`: Use to set steps, tool calls, tokens, time, cost and retry limits for an agent.
- `guardrails`: Use to define input and output controls for an LLM, RAG or agent system.
- `hitl-matrix`: Use to decide which agent actions run alone, need human confirmation, or are forbidden.
- `prompt-design`: Use to write, version and test prompts for an LLM or small language model.
- `rag-spec`: Use to design retrieval augmented generation: sources, indexing, permissions, search and updates.
- `router-genai`: Use when a genai request needs routing: prompt-design, rag-spec, tool-registry, hitl-matrix, agent-limits, guardrails.
- `tool-registry`: Use to list and specify the tools an agent may call, with schemas, permissions and errors.

## Commands

- `/ddi-os-genai:ddi-os-agent`: Specify the tools of an agent.
- `/ddi-os-genai:ddi-os-rag`: Design retrieval augmented generation.
