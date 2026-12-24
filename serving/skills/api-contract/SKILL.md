---
name: api-contract
description: "Use to define or change a REST API contract with OpenAPI."
---

# Api Contract

1. Read `claude-docs/PROJECT.md`, `DATA.md` and `GUARDRAILS.md`.
2. Copy `assets/template.openapi.yaml` into `contracts/api/`, rename it, and replace every example. Update the existing contract if there is one.
3. Change the contract before the code. Name the file `<module>.openapi.yaml`.
4. Writes need an `Idempotency-Key`. No personal data in URLs. The tenant comes from the token.
5. Errors use RFC 9457 `application/problem+json`.
6. List what is still `TBD` and who can fill it.
