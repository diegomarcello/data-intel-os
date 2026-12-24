---
name: event-contract
description: "Use to define or change events with AsyncAPI."
---

# Event Contract

1. Read `claude-docs/PROJECT.md`, `DATA.md` and `GUARDRAILS.md`.
2. Copy `assets/template.asyncapi.yaml` into `contracts/events/`, rename it, and replace every example. Update the existing contract if there is one.
3. Consumers must accept the same message twice without changing the result.
4. Version the channel for a breaking change. Send record IDs, not personal data.
5. List what is still `TBD` and who can fill it.
