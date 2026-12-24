---
name: inference-service
description: "Use to expose a model or rules as an online or batch inference service."
---

# Inference Service

1. Read `claude-docs/PROJECT.md`, `DATA.md` and `GUARDRAILS.md`.
2. Copy `assets/template.md` to `docs/serving/INF-NNNN-short-name.md`, with the next free number. Update the file if one already covers this.
3. Measure latency and cost before optimizing.
4. Include health check, timeout, input validation, model version in the response, and a fallback.
5. List what is still `TBD` and who can fill it.
