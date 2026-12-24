---
id: "THR-0000"
title: "TBD"
owner: "TBD"
status: "draft" # draft | in review | approved | superseded
updated_on: "YYYY-MM-DD"
---

# THR-0000: TBD

## 1. Scope
Included and excluded: TBD

## 2. Protected data
| Data | Sensitivity | Location | Effect of leak |
|---|---|---|---|

## 3. Data flow
```mermaid
flowchart LR
    U([User]) -->|HTTPS| A[API] --> D[(Database)]
    A --> E[External provider]
```

## 4. Threats
| STRIDE | Threat | Likelihood | Impact | Control | Status |
|---|---|---|---|---|---|
| Spoofing |  |  |  |  |  |
| Tampering |  |  |  |  |  |
| Repudiation |  |  |  |  |  |
| Information disclosure |  |  |  |  |  |
| Denial of service |  |  |  |  |  |
| Elevation of privilege |  |  |  |  |  |

## 5. Required controls
- [ ] Every route authenticates and authorizes.
- [ ] Tenant isolation has a test.
- [ ] Audit cannot be changed by users.
- [ ] Secrets are in a vault.
- [ ] Logs have no personal data.

## 6. Compliance
| Standard | Applies | Requirement | Evidence | Owner |
|---|---|---|---|---|

## 7. Accepted risks
| Risk | Reason | Accepted by | Review date |
|---|---|---|---|
