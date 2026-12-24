---
name: approach-selection
description: "Use to choose between rules, machine learning, deep learning, LLM, agent or RPA for a problem."
---

# Approach Selection

1. Read `claude-docs/PROJECT.md`, `DATA.md` and `GUARDRAILS.md`.
2. Copy `assets/template.md` to `docs/modeling/SEL-NNNN-short-name.md`, with the next free number. Update the file if one already covers this.
3. Order: rules if an area can write them; ML if labeled tabular data exists; deep learning only if it beats ML; agent for free text that needs tools; RPA only without an integration.
4. Record the decision with an ADR.
5. List what is still `TBD` and who can fill it.
