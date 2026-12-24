---
id: "LIM-0000"
title: "TBD"
owner: "TBD"
status: "draft" # draft | in review | approved | superseded
updated_on: "YYYY-MM-DD"
---

# LIM-0000: TBD

## 1. Per run
| Limit | Value | When reached |
|---|---|---|
| Steps |  |  |
| Tool calls |  |  |
| Identical calls in a row |  |  |
| Tokens |  |  |
| Total time |  |  |
| Cost |  |  |

## 2. Per period
| Scope | Limit | Period | Action |
|---|---|---|---|

## 3. Retries
| Error | Attempts | Wait | After the last one |
|---|---|---|---|
| Timeout |  |  |  |
| Rate limit |  |  |  |
| Invalid input |  |  |  |
| No permission (0 attempts) |  |  |  |

## 4. State
| Item | Value |
|---|---|
| Stored data |  |
| Location |  |
| Retention |  |
| Resume after failure |  |

## 5. Stop response
What was done, what was not, why, and the next step for the person.

## 6. Tests
- [ ] Stops at each limit.
- [ ] Never repeats a write after a failure.
