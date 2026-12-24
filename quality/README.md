# Quality

Evaluations, red team, model cards and system cards.

Plugin: `ddi-os-quality` · Status: beta.

Needs `ddi-os-core`, and a `claude-docs/PROJECT.md` that you confirmed.

## Install

```
/plugin marketplace add diegomarcello/data-intel-os
/plugin install ddi-os-quality@data-intel-os
```

Details: [installation guide](https://github.com/diegomarcello/data-intel-os/blob/main/INSTALLATION.md).

## Agents

- `ddi-os-eval-engineer`: Use to design and run evaluations of a model, rules engine, LLM, RAG or agent, and to document the results.
- `ddi-os-red-teamer`: Use to attack-test an LLM, RAG, agent or other intelligent system in a test environment and report the findings.

## Skills

- `eval-spec`: Use to define how a model, rules engine, LLM, RAG or agent is evaluated, with metrics, datasets and release limits.
- `model-card`: Use to document one model: purpose, versions, results, limits, cost.
- `red-team`: Use to plan, run and report attack tests on an intelligent system: prompt injection, data leaks, privilege abuse, unsafe actions.
- `router-quality`: Use when a quality request needs routing: evaluation, red team, model card or system card.
- `system-card`: Use to document a whole intelligent system before production: components, data sent outside, limits, approvals.

## Commands

- `/ddi-os-quality:ddi-os-eval`: Define or run an evaluation.
- `/ddi-os-quality:ddi-os-red-team`: Run attack tests in a test environment.
