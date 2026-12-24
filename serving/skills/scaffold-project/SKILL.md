---
name: scaffold-project
description: "Use to create a new repository, service or library from a boilerplate."
---

# Scaffold Project

1. Read `claude-docs/PROJECT.md`, `DATA.md` and `GUARDRAILS.md`.
2. Copy `assets/template.md` to `docs/architecture/SCAFFOLD-NNNN-short-name.md`, with the next free number. Update the file if one already covers this.
3. Never scaffold over an existing project.
4. Look for a boilerplate folder with `new.sh`. Read `claude-docs/ARCHITECTURE.md` for its path; if absent, ask the user and record it there.
5. Run `./new.sh` with no arguments to list options. Show your choice and reason and wait for approval.
6. Run `./new.sh <boilerplate> <destination> <name>`, then the install, format and check commands of the new project.
7. Without a boilerplate folder, propose a structure and wait for approval.
8. List what is still `TBD` and who can fill it.
