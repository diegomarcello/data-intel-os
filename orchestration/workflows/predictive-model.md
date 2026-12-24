# Predictive model

| Step | Stage | Skill | Gate |
|---|---|---|---|
| 1 | Contract the data | `ddi-os-data:data-contract` | Data owner approves |
| 2 | Check quality | `ddi-os-data:data-quality` | Findings resolved or accepted |
| 3 | Train and compare | `ddi-os-modeling:experiment-design` | A person picks the champion |
| 4 | Evaluate | `ddi-os-quality:eval-spec` | Release limits met |
| 5 | Document | `ddi-os-quality:model-card` | Model owner signs |
| 6 | Serve | `ddi-os-serving:inference-service` | Release approved |
| 7 | Monitor | `ddi-os-operations:drift-monitoring` | Alerts have an owner |
