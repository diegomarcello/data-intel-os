# Core

Project kickoff, project documents and routing. Install first.

Plugin: `ddi-os-core` · Status: beta.

## Install

```
/plugin marketplace add diegomarcello/data-intel-os
/plugin install ddi-os-core@data-intel-os
```

Details: [installation guide](https://github.com/diegomarcello/data-intel-os/blob/main/INSTALLATION.md).

## Agents

- `ddi-os-kickoff`: Creates the claude-docs folder with the project documents. Run it before any other ddi-os agent, on a new or existing project.

## Skills

- `plugin-guide`: Use when the user asks what data-intel-os can do, which plugin, skill or command fits a task, or how to start. Read-only.
- `project-kickoff`: Use at the start of any project, before other ddi-os agents run, to create or update the claude-docs folder that describes the project. Also when the user says start, set up or onboard a project.
- `router-core`: Use when a machine learning or intelligent-solution request needs routing to the right ddi-os plugin or agent.

## Commands

- `/ddi-os-core:ddi-os-guide`: Explain data-intel-os and recommend what to use for a task.
- `/ddi-os-core:ddi-os-kickoff`: Create the claude-docs folder for this project.
