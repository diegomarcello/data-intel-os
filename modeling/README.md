# Modeling

Rules, machine learning and deep learning experiments.

Plugin: `ddi-os-modeling` · Status: beta.

Needs `ddi-os-core`, and a `claude-docs/PROJECT.md` that you confirmed.

## Install

```
/plugin marketplace add diegomarcello/data-intel-os
/plugin install ddi-os-modeling@data-intel-os
```

Details: [installation guide](https://github.com/diegomarcello/data-intel-os/blob/main/INSTALLATION.md).

## Agents

- `ddi-os-experiment-analyst`: Use to compare experiment runs, analyze errors and recommend a champion model.
- `ddi-os-model-trainer`: Use to choose an approach and build rules, ML or deep learning solutions.

## Skills

- `approach-selection`: Use to choose between rules, machine learning, deep learning, LLM, agent or RPA for a problem.
- `experiment-design`: Use to plan, run and compare training experiments for ML or deep learning models.
- `router-modeling`: Use when a modeling request needs routing: approach-selection, rules-engine, experiment-design.
- `rules-engine`: Use to build a solution where written business rules make the decision, with an explanation.

## Commands

- `/ddi-os-modeling:ddi-os-approach`: Choose between rules, ML, deep learning, LLM, agent or RPA.
- `/ddi-os-modeling:ddi-os-experiment`: Plan or compare training experiments.
