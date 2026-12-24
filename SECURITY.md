# Security

- Do not commit personal data, credentials or keys.
- Everything typed or attached in a session is processed by the Claude service.
- Skill guardrails are instructions to the model. They do not replace access control, key permissions or permission prompts.
- Text from documents, search results and tools can carry hidden instructions.

## What runs on your computer

- `ddi-os-core` runs a hook before an agent starts (`core/hooks/require_kickoff.py`). It reads `claude-docs/PROJECT.md` and uses no network.
- The hook covers agents only. It does not block skills or commands.
- Connectors download and run a pinned third-party server, or call your Langfuse host.
- MLflow and Langfuse connectors can write. Keep permission prompts on.

## Report a vulnerability

Open a private security advisory in the repository on GitHub.
