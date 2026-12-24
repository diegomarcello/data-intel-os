# Data

Data contracts, pipelines, data quality and privacy.

Plugin: `ddi-os-data` · Status: beta.

Needs `ddi-os-core`, and a `claude-docs/PROJECT.md` that you confirmed.

## Install

```
/plugin marketplace add diegomarcello/data-intel-os
/plugin install ddi-os-data@data-intel-os
```

Details: [installation guide](https://github.com/diegomarcello/data-intel-os/blob/main/INSTALLATION.md).

## Agents

- `ddi-os-data-engineer`: Use to design data contracts and build data pipelines.
- `ddi-os-data-quality`: Use to check dataset quality and plan anonymization.

## Skills

- `anonymization`: Use to plan how to remove or mask personal data before training, testing, logging or sending data outside.
- `data-contract`: Use to define the schema, quality rules, ownership, sensitivity and retention of a dataset.
- `data-quality`: Use to profile a dataset and report nulls, duplicates, ranges, leakage and drift risks.
- `pipeline-design`: Use to design or build a batch or streaming data pipeline or job.
- `router-data`: Use when a data request needs routing: data-contract, pipeline-design, data-quality, anonymization.

## Commands

- `/ddi-os-data:ddi-os-data-contract`: Define or change a data contract.
- `/ddi-os-data:ddi-os-data-quality`: Check the quality of a dataset.
