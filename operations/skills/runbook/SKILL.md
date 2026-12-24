---
name: runbook
description: "Use to write what to do when an alert fires, or to guide a live incident."
---

# Runbook

1. Read `claude-docs/PROJECT.md`, `DATA.md` and `GUARDRAILS.md`.
2. Copy `assets/template.md` to `docs/operations/RUN-NNNN-short-name.md`, with the next free number. Update the file if one already covers this.
3. Use only commands that exist. Mark untested ones.
4. During an incident, ask before any command that changes production.
5. List what is still `TBD` and who can fill it.
