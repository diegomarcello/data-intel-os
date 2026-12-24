---
id: "C4-0000"
title: "TBD"
owner: "TBD"
status: "draft" # draft | in review | approved | superseded
updated_on: "YYYY-MM-DD"
---

# C4-0000: TBD

## 1. Context
```mermaid
flowchart TB
    U([User]) -->|uses| S[System]
    S -->|sends| E[External system]
```

## 2. Containers
```mermaid
flowchart TB
    U([User]) -->|HTTPS| W[Web]
    W -->|REST| A[API]
    A -->|SQL| D[(Database)]
```

| Container | Function | Technology | Owner | ADR |
|---|---|---|---|---|

## 3. Components
```mermaid
flowchart LR
    R[Routes] --> S[Service] --> D[Data access]
```

## 4. Trust boundaries
| Boundary | What crosses it | Control |
|---|---|---|

## 5. Checks
- [ ] Each link has a verb or protocol.
- [ ] Each container has an owner.
