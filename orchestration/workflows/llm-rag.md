# LLM or RAG feature

| Step | Stage | Skill | Gate |
|---|---|---|---|
| 1 | Design retrieval | `ddi-os-genai:rag-spec` | Content approver accepts sources |
| 2 | Write prompts | `ddi-os-genai:prompt-design` | Test cases pass |
| 3 | Add guardrails | `ddi-os-genai:guardrails` | Owner approves limits |
| 4 | Evaluate | `ddi-os-quality:eval-spec` | Release limits met |
| 5 | Attack test | `ddi-os-quality:red-team` | No open critical or high finding |
| 6 | Plan fallback | `ddi-os-operations:fallback` | Kill switch tested |
