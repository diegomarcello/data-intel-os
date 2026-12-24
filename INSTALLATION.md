# Installation

| Item | Value |
|---|---|
| Repository | https://github.com/diegomarcello/data-intel-os |
| Marketplace name | `data-intel-os` |

## Requirements

- Claude Code with Git, or a paid plan in claude.ai or the desktop app.
- `python3` for the gate hook.
- [uv](https://docs.astral.sh/uv/) for the Postgres, MLflow and Qdrant connectors.

Using Claude consumes your plan and can create charges. External services are billed by their providers. Set a spending limit first.

## Claude Code

```bash
claude plugin marketplace add https://github.com/diegomarcello/data-intel-os.git
claude plugin install ddi-os-core@data-intel-os
claude plugin install ddi-os-quality@data-intel-os
```

Install `ddi-os-core` first. Add only the other plugins you use.

| Plugin | Use it for |
|---|---|
| `ddi-os-core` | Project kickoff, project documents and routing. Install first. |
| `ddi-os-discovery` | Problem framing, requirements, user flows and architecture decisions. |
| `ddi-os-data` | Data contracts, pipelines, data quality and privacy. |
| `ddi-os-modeling` | Rules, machine learning and deep learning experiments. |
| `ddi-os-genai` | LLM, RAG, agents, tools and guardrails. |
| `ddi-os-quality` | Evaluations, red team, model cards and system cards. |
| `ddi-os-serving` | APIs, events, inference and delivery. |
| `ddi-os-operations` | SLOs, runbooks, drift, fallback and threat models. |
| `ddi-os-postgres` | Connector: Read-only PostgreSQL access. |
| `ddi-os-mlflow` | Connector: MLflow experiments, runs and models. |
| `ddi-os-qdrant` | Connector: Read-only Qdrant search. |
| `ddi-os-langfuse` | Connector: Langfuse traces, prompts and scores. |

## claude.ai and desktop app

Open **Customize**, **Plugins**, **Add**, **Add marketplace**, **Add from a repository**, and enter `diegomarcello/data-intel-os`. This path was not tested with this repository.

## Share with a team

In the team repository:

```bash
claude plugin marketplace add https://github.com/diegomarcello/data-intel-os.git --scope project
claude plugin install ddi-os-core@data-intel-os --scope project
```

Commit `.claude/settings.json`.

## Update

```bash
claude plugin marketplace update data-intel-os
claude plugin update ddi-os-core@data-intel-os
```

## Troubleshooting

| Problem | What to do |
|---|---|
| "Project documents are missing or not confirmed" | Run `/ddi-os-core:ddi-os-kickoff` and confirm `PROJECT.md` |
| SSH authentication failed | Add the marketplace with the full `https://` address |
| Connector does not start | Check `uv` and the variables in the connector README |
