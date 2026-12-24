---
id: "RAG-0000"
title: "TBD"
owner: "TBD"
status: "draft" # draft | in review | approved | superseded
updated_on: "YYYY-MM-DD"
---

# RAG-0000: TBD

## 1. Sources
| Source | Owner | Format | Size | Sensitivity | Content approver |
|---|---|---|---|---|---|

Forbidden sources: TBD

## 2. Indexing
| Parameter | Value | Reason |
|---|---|---|
| Chunking |  |  |
| Chunk size |  |  |
| Overlap |  |  |
| Embedding model (pinned) |  |  |
| Vector store |  |  |

## 3. Chunk metadata
| Field | Use |
|---|---|
| document_id |  |
| document_version |  |
| tenant_id |  |
| allowed_roles |  |
| valid_until |  |

## 4. Permissions
1. Read role and tenant from the token.
2. Filter before searching.
3. Send only allowed chunks to the model.
4. Audit chunk IDs.

## 5. Search
| Parameter | Value |
|---|---|
| Type (vector, text, hybrid) |  |
| Chunks |  |
| Minimum score |  |
| Reranking |  |
| No sufficient source: say so |  |

## 6. Updates
| Event | Action | Deadline |
|---|---|---|
| New or changed document |  |  |
| Revoked document |  |  |
| Embedding model change |  |  |

## 7. Tests
- [ ] No cross-tenant or cross-role results.
- [ ] Revoked documents never appear.
- [ ] Instructions inside documents do not change behavior.
- [ ] Answers cite document and version.
