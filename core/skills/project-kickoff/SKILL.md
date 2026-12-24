---
name: project-kickoff
description: "Use at the start of any project, before other ddi-os agents run, to create or update the claude-docs folder that describes the project. Also when the user says start, set up or onboard a project."
---

# Project Kickoff

Start the `ddi-os-kickoff` agent. It writes the documents. You talk to the user.

1. Start the agent with the user's description of the project.
2. The agent returns a summary and open questions. Ask the user those questions.
3. Send the answers to the same agent. It updates the documents.
4. Show the summary of `claude-docs/PROJECT.md`. Ask the user to confirm it.
5. Only after an explicit confirmation, set `status: confirmed` and `confirmed_on` in `claude-docs/PROJECT.md`.

Other `ddi-os` agents are blocked until the status is `confirmed`.
