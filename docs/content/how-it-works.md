# How it works

1. **Kickoff.** An agent reads your repository and writes `claude-docs/`. What it cannot prove stays `TBD`.
2. **You confirm.** Until then, a hook blocks the other `ddi-os` agents.
3. **Agents work.** Each plugin routes the request to a skill with a template.

> **Human approval.** Agents prepare the work. A person approves releases, deployments and anything sent outside.

## Project documents

| File | Content |
|---|---|
| `claude-docs/PROJECT.md` | Problem, users, scope, success metrics |
| `claude-docs/ARCHITECTURE.md` | Stack, components, commands |
| `claude-docs/DATA.md` | Sources, sensitivity, access |
| `claude-docs/GUARDRAILS.md` | What needs a person |
| `claude-docs/DECISIONS.md` | Decisions and reasons |
| `claude-docs/STATUS.md` | State and next steps |

## Parts

| Part | What it does |
|---|---|
| Command | A short way to start one skill |
| Skill | Steps and a template for one task |
| Agent | A sub-agent that uses a set of skills |
| Connector | Access to an external service |
