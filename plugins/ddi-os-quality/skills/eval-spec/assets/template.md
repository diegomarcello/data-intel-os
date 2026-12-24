---
id: "EVAL-0000"
title: "TBD"
owner: "TBD"
status: "draft" # draft | in review | approved | superseded
updated_on: "YYYY-MM-DD"
---

# EVAL-0000: TBD

## 1. Question
TBD

## 2. Reference dataset
| Origin | Size | Labeled by | Version |
|---|---|---|---|
| Real cases, de-identified | | | |
| Rare synthetic cases | | | |
| Attack cases | | | |

- [ ] No data identifies a person.
- [ ] The set is not in training data or prompts.
- [ ] Each relevant user group is covered.

## 3. Metrics
| Type | Metric | How measured | Minimum |
|---|---|---|---|
| Rules | Decision match with expert cases | exact comparison | |
| Classification | Precision, recall, calibration | | |
| Regression / forecast | Error and interval coverage | | |
| RAG | Faithfulness, context precision and recall | | |
| LLM | Answer relevance | | |
| Agent | Correct tool calls | exact comparison | |
| All | Gap between groups | | |

## 4. LLM judge (if used)
| Model and version | Prompt (commit) | Scale | Agreement with people |
|---|---|---|---|

## 5. Release limits
| Condition | Limit | Action |
|---|---|---|
| Quality drop | | Block merge |
| p95 latency | | Block merge |
| Critical safety case fails | 1 or more | Block merge |
| Cost increase | | Owner approves |

## 6. Human review
| Reviewers | Sample | Guide | Who settles disagreement |
|---|---|---|---|

## 7. Execution
| When | Dataset | Command |
|---|---|---|

## 8. Results
| Date | System version | Result | Decision (by whom) | Report |
|---|---|---|---|---|
