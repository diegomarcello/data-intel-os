# Discovery

Problem framing, requirements, user flows and architecture decisions.

Plugin: `ddi-os-discovery` · Status: beta.

Needs `ddi-os-core`, and a `claude-docs/PROJECT.md` that you confirmed.

## Install

```
/plugin marketplace add diegomarcello/data-intel-os
/plugin install ddi-os-discovery@data-intel-os
```

Details: [installation guide](https://github.com/diegomarcello/data-intel-os/blob/main/INSTALLATION.md).

## Agents

- `ddi-os-architect`: Use for technical design: RFC, ADR, C4 diagrams and design documents.
- `ddi-os-problem-framer`: Use to turn an idea or request into a PRD and user flow before any technical design.

## Skills

- `adr`: Use to record one architecture or technology decision and its reason.
- `c4-diagrams`: Use to draw the system context, containers, components and trust boundaries.
- `prd`: Use to define the problem, users, scope, requirements and success metrics of a feature or solution.
- `rfc`: Use to compare technical options and ask for a decision before building.
- `router-discovery`: Use when a discovery request needs routing: prd, user-flow, rfc, adr, c4-diagrams, tdd.
- `tdd`: Use to write the technical design document of a feature, service, library or pipeline.
- `user-flow`: Use to describe the steps a user takes, with exceptions, failures and screen states.

## Commands

- `/ddi-os-discovery:ddi-os-adr`: Record an architecture decision.
- `/ddi-os-discovery:ddi-os-prd`: Write or update a PRD.
