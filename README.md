# data-intel-os

Claude Code plugins for daily machine learning and intelligent-solution work, with or without ML.

> **Status: beta (0.1.0-beta.2).** Not yet tried on real projects. Read [CONTENT-REVIEW.md](CONTENT-REVIEW.md).

Site: https://diegomarcello.github.io/data-intel-os/

## Install

```
/plugin marketplace add diegomarcello/data-intel-os
/plugin install ddi-os-core@data-intel-os
```

See [INSTALLATION.md](INSTALLATION.md).

## First use

1. Open your project in Claude Code.
2. Run `/ddi-os-core:ddi-os-kickoff <describe the project>`.
3. Answer the questions and confirm `claude-docs/PROJECT.md`.
4. Not sure what next? Run `/ddi-os-core:ddi-os-guide`.

## Plugins

| Folder | Plugin | Content |
|---|---|---|
| [core](core/) | `ddi-os-core` | Project kickoff, project documents and routing. Install first. |
| [discovery](discovery/) | `ddi-os-discovery` | Problem framing, requirements, user flows and architecture decisions. |
| [data](data/) | `ddi-os-data` | Data contracts, pipelines, data quality and privacy. |
| [modeling](modeling/) | `ddi-os-modeling` | Rules, machine learning and deep learning experiments. |
| [genai](genai/) | `ddi-os-genai` | LLM, RAG, agents, tools and guardrails. |
| [quality](quality/) | `ddi-os-quality` | Evaluations, red team, model cards and system cards. |
| [serving](serving/) | `ddi-os-serving` | APIs, events, inference and delivery. |
| [operations](operations/) | `ddi-os-operations` | SLOs, runbooks, drift, fallback and threat models. |
| [connectors/postgres](connectors/postgres/) | `ddi-os-postgres` | Connector: Read-only PostgreSQL access. |
| [connectors/mlflow](connectors/mlflow/) | `ddi-os-mlflow` | Connector: MLflow experiments, runs and models. |
| [connectors/qdrant](connectors/qdrant/) | `ddi-os-qdrant` | Connector: Read-only Qdrant search. |
| [connectors/langfuse](connectors/langfuse/) | `ddi-os-langfuse` | Connector: Langfuse traces, prompts and scores. |

## Layout

```
.claude-plugin/marketplace.json   plugin registry
<plugin>/                         README, CLAUDE.md, agents, commands, skills
connectors/<service>/             one MCP connector per plugin
orchestration/                    workflows and handoffs
standards/  templates/            rules and models for new files
docs/                             documentation site
tests/                            automated tests
```

## Documentation

- [Installation](INSTALLATION.md)
- [Orchestration](orchestration/ORCHESTRATION.md)
- [Conventions](CONVENTIONS.md)
- [Skill authoring standard](SKILL-AUTHORING-STANDARD.md)
- [Contributing](CONTRIBUTING.md)
- [Security](SECURITY.md)
- [Changelog](CHANGELOG.md)
- [Content review](CONTENT-REVIEW.md)
- [TODO](TODO.md)

## License

Apache 2.0 with the Commons Clause: use, change and contribute, but do not sell. Source-available, not OSI open source. See [LICENSE](LICENSE).
