# Serving

APIs, events, inference and delivery.

Plugin: `ddi-os-serving` · Status: beta.

Needs `ddi-os-core`, and a `claude-docs/PROJECT.md` that you confirmed.

## Install

```
/plugin marketplace add diegomarcello/data-intel-os
/plugin install ddi-os-serving@data-intel-os
```

Details: [installation guide](https://github.com/diegomarcello/data-intel-os/blob/main/INSTALLATION.md).

## Agents

- `ddi-os-api-builder`: Use to design API and event contracts and build services from them.
- `ddi-os-inference-engineer`: Use to serve and optimize model inference and plan safe releases.

## Skills

- `api-contract`: Use to define or change a REST API contract with OpenAPI.
- `event-contract`: Use to define or change events with AsyncAPI.
- `inference-service`: Use to expose a model or rules as an online or batch inference service.
- `router-serving`: Use when a serving request needs routing: api-contract, event-contract, scaffold-project, inference-service.
- `scaffold-project`: Use to create a new repository, service or library from a boilerplate.

## Commands

- `/ddi-os-serving:ddi-os-api`: Define or change an API contract.
- `/ddi-os-serving:ddi-os-scaffold`: Create a project from a boilerplate.
