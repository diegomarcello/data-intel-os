# Production incident

| Step | Stage | Skill | Gate |
|---|---|---|---|
| 1 | Diagnose | `ddi-os-operations:runbook` | A person runs each change |
| 2 | Fall back | `ddi-os-operations:fallback` | Authorized person turns the switch |
| 3 | Check drift | `ddi-os-operations:drift-monitoring` | Cause confirmed |
| 4 | Record the decision | `ddi-os-discovery:adr` | Team accepts |
