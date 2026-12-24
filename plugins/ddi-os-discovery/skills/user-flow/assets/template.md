---
id: "FLOW-0000"
title: "TBD"
owner: "TBD"
status: "draft" # draft | in review | approved | superseded
updated_on: "YYYY-MM-DD"
---

# FLOW-0000: TBD

## 1. Summary
| Field | Value |
|---|---|
| User |  |
| Goal |  |
| Start |  |
| End |  |
| Design link |  |

## 2. Diagram
```mermaid
flowchart TD
    A[Start] --> B[User step]
    B --> C{Valid?}
    C -- Yes --> D[Save]
    C -- No --> E[Show error]
    E --> B
```

## 3. Main flow
| Step | Actor | Action | System response |
|---|---|---|---|

## 4. Exceptions
| ID | Condition | Response | Next step |
|---|---|---|---|

## 5. Failures
| ID | Failure | What the user sees | How the user continues |
|---|---|---|---|

## 6. Handoffs
| From | To | Data | Deadline | If not confirmed |
|---|---|---|---|---|

## 7. Screen states
| Screen | Empty | Loading | Error | No permission |
|---|---|---|---|---|

## 8. Checks
- [ ] Works with the keyboard only.
- [ ] No state depends on color alone.
- [ ] Each failure has a message and a next step.
