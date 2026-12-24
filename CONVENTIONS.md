# Conventions

## Names

- Folders and files: lowercase `kebab-case`, in English.
- Plugins: `ddi-os-<folder>`. Agents: `ddi-os-<role>`. Commands: `ddi-os-<action>`. Connector servers: `ddi-os-<service>`.
- Skill names are unique and never equal a built-in command.
- Each plugin with tasks has one `router-<folder>` skill.

## Frontmatter

| File | Fields |
|---|---|
| `SKILL.md` | `name`, `description` |
| Agent | `name`, `description`, `model` (the kickoff agent also sets `tools`) |
| Command | `description`, `argument-hint` |

Skill and agent descriptions say when to use them.

## Versions

All plugins share one version. A change that users must receive needs a new version.

## Layout

```
<plugin>/
  .claude-plugin/plugin.json
  README.md  CLAUDE.md
  agents/  commands/  skills/<skill>/SKILL.md, assets/
```

## External services

- Pin the server version. Read-only by default.
- State in the plugin README what was tested against a real service.
