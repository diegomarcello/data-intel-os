# Daily use

Ask in your own words, or run a command. The text after the command describes your task.

| You want to | Command |
|---|---|
| Explain data-intel-os and recommend what to use for a task | `/ddi-os-core:ddi-os-guide <task, optional>` |
| Create the claude-docs folder for this project | `/ddi-os-core:ddi-os-kickoff <project description>` |
| Record an architecture decision | `/ddi-os-discovery:ddi-os-adr <decision>` |
| Write or update a PRD | `/ddi-os-discovery:ddi-os-prd <idea or feature>` |
| Define or change a data contract | `/ddi-os-data:ddi-os-data-contract <dataset>` |
| Check the quality of a dataset | `/ddi-os-data:ddi-os-data-quality <dataset>` |
| Choose between rules, ML, deep learning, LLM, agent or RPA | `/ddi-os-modeling:ddi-os-approach <problem>` |
| Plan or compare training experiments | `/ddi-os-modeling:ddi-os-experiment <model>` |
| Specify the tools of an agent | `/ddi-os-genai:ddi-os-agent <agent>` |
| Design retrieval augmented generation | `/ddi-os-genai:ddi-os-rag <use case>` |
| Define or run an evaluation | `/ddi-os-quality:ddi-os-eval <system or model>` |
| Run attack tests in a test environment | `/ddi-os-quality:ddi-os-red-team <system or model>` |
| Define or change an API contract | `/ddi-os-serving:ddi-os-api <module>` |
| Create a project from a boilerplate | `/ddi-os-serving:ddi-os-scaffold <type and name>` |
| Write a runbook or guide an incident | `/ddi-os-operations:ddi-os-runbook <alert or incident>` |
| Threat model a system | `/ddi-os-operations:ddi-os-threat-model <system>` |

## Examples

```
/ddi-os-discovery:ddi-os-prd predict which orders will be late
/ddi-os-modeling:ddi-os-approach route support tickets to the right team
/ddi-os-quality:ddi-os-eval the ticket classifier
```

## Good habits

- Confirm `claude-docs/` again when the scope changes.
- Ask for what is still `TBD` before you approve a document.
- Read a command before you allow it to run.
