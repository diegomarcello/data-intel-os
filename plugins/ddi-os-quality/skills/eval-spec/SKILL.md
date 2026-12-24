---
name: eval-spec
description: "Use to define how a model, rules engine, LLM, RAG or agent is evaluated, with metrics, datasets and release limits."
---

# Eval Spec

1. Read `claude-docs/PROJECT.md`.
2. Copy `assets/template.md` to `docs/ai/EVAL-NNNN-short-name.md`, with the next free number.
3. State the question the evaluation must answer. Keep only the metric rows that fit the intelligence type.
4. Set release limits with the user. Mark them as assumptions until a first measurement.
5. Run the evaluation only with commands that exist in the repository. Record the real results.
6. List every field still `TBD` and who can fill it.
