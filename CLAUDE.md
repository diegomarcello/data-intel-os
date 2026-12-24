# Contributing to data-intel-os

- Write everything in English.
- Plugin names, agent names and connector names start with `ddi-os-`.
- Each plugin has one router skill. Each task has one skill, with templates in `assets/`.
- Each new agent reads `claude-docs/` first. The gate hook covers it by its name prefix.
- Add the plugin to `.claude-plugin/marketplace.json` and to `plugins/ddi-os-core/skills/router-core`.
