# ddi-os-qdrant

Read-only Qdrant search.

Status: beta. Not tested against a live service.

## Install

```
/plugin marketplace add diegomarcello/data-intel-os
/plugin install ddi-os-qdrant@data-intel-os
```

Details: [installation guide](https://github.com/diegomarcello/data-intel-os/blob/main/INSTALLATION.md).

## Setup and safety

Set `DDI_OS_QDRANT_URL`, `DDI_OS_QDRANT_COLLECTION` and, if needed, `DDI_OS_QDRANT_API_KEY` (use a read-only key).

Never write these values in the repository.
