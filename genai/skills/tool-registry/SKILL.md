---
name: tool-registry
description: "Use to list and specify the tools an agent may call, with schemas, permissions and errors."
---

# Tool Registry

1. Read `claude-docs/PROJECT.md`, `DATA.md` and `GUARDRAILS.md`.
2. Copy `assets/template.md` to `docs/ai/TOOL-NNNN-short-name.md`, with the next free number. Update the file if one already covers this.
3. A tool that is not listed is forbidden.
4. The server validates input and permissions. The model never chooses the tenant.
5. List what is still `TBD` and who can fill it.
