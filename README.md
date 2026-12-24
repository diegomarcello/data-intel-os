# data-intel-os

**Beta** (0.1.0-beta.1): not yet tried on real projects.

Claude Code plugins for daily machine learning and intelligent-solution work, with or without ML.

| Plugin | Content |
|---|---|
| `ddi-os-core` | Project kickoff, project documents and routing. Install first. |
| `ddi-os-data` | Data contracts, pipelines, data quality and privacy. |
| `ddi-os-discovery` | Problem framing, requirements, user flows and architecture decisions. |
| `ddi-os-genai` | LLM, RAG, agents, tools and guardrails. |
| `ddi-os-langfuse` | Connector: Langfuse traces, prompts and scores. |
| `ddi-os-mlflow` | Connector: MLflow experiments, runs and models. |
| `ddi-os-modeling` | Rules, machine learning and deep learning experiments. |
| `ddi-os-operations` | SLOs, runbooks, drift, fallback and threat models. |
| `ddi-os-postgres` | Connector: Read-only PostgreSQL access. |
| `ddi-os-qdrant` | Connector: Read-only Qdrant search. |
| `ddi-os-quality` | Evaluations, red team, model cards and system cards. |
| `ddi-os-serving` | APIs, events, inference and delivery. |

## Install

```
/plugin marketplace add diegomarcello/data-intel-os
/plugin install ddi-os-core@data-intel-os
/plugin install ddi-os-quality@data-intel-os
```

Install only the plugins you need. Then run `/ddi-os-core:ddi-os-kickoff` in your project.

The gate hook needs `python3`. Connectors other than Langfuse need [uv](https://docs.astral.sh/uv/). Each connector README lists its variables.

## Develop

```
python3 -m unittest discover -s tests
claude plugin validate .
```

## License

Apache 2.0 with the Commons Clause: use, change and contribute, but do not sell. Source-available, not OSI open source. See `LICENSE`.
