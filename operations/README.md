# Operations

SLOs, runbooks, drift, fallback and threat models.

Plugin: `ddi-os-operations` · Status: beta.

Needs `ddi-os-core`, and a `claude-docs/PROJECT.md` that you confirmed.

## Install

```
/plugin marketplace add diegomarcello/data-intel-os
/plugin install ddi-os-operations@data-intel-os
```

Details: [installation guide](https://github.com/diegomarcello/data-intel-os/blob/main/INSTALLATION.md).

## Agents

- `ddi-os-drift-monitor`: Use to plan and check drift monitoring, fallback and kill switch.
- `ddi-os-reliability-engineer`: Use to set SLOs, write runbooks and help with incidents.
- `ddi-os-security-reviewer`: Use to threat model a system and review its controls.

## Skills

- `drift-monitoring`: Use to define how to detect and react to data, model or quality drift.
- `fallback`: Use to define fallback, kill switch and human escalation for an intelligent system.
- `router-operations`: Use when a operations request needs routing: slo, runbook, drift-monitoring, fallback, threat-model.
- `runbook`: Use to write what to do when an alert fires, or to guide a live incident.
- `slo`: Use to set service level indicators, objectives, error budget and alerts.
- `threat-model`: Use to analyze threats and controls of a system with STRIDE.

## Commands

- `/ddi-os-operations:ddi-os-runbook`: Write a runbook or guide an incident.
- `/ddi-os-operations:ddi-os-threat-model`: Threat model a system.
