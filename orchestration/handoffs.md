# Handoffs

| From | To | What is handed over | Receiver checks |
|---|---|---|---|
| discovery | data, modeling, genai | PRD with acceptance criteria | Each requirement is testable |
| data | modeling | Data contract and quality report | Sensitivity and leakage |
| modeling, genai | quality | Version to evaluate, commit, dataset | Versions are pinned |
| quality | serving | Evaluation result and decision | A person approved |
| serving | operations | Version, rollback command, targets | Runbook and alerts exist |
| operations | discovery | Incident findings | An ADR or a PRD records the change |

The sender keeps ownership until the receiver confirms.
