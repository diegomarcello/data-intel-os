# ddi-os-langfuse

Langfuse traces, prompts and scores.

Status: beta. Not tested against a live service.

## Install

```
/plugin marketplace add diegomarcello/data-intel-os
/plugin install ddi-os-langfuse@data-intel-os
```

Details: [installation guide](https://github.com/diegomarcello/data-intel-os/blob/main/INSTALLATION.md).

## Setup and safety

Set `DDI_OS_LANGFUSE_HOST` and `DDI_OS_LANGFUSE_AUTH` (base64 of `public_key:secret_key`). This server has write tools. Keep the permission prompt on for them.

Never write these values in the repository.
