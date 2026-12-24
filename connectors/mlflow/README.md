# ddi-os-mlflow

MLflow experiments, runs and models.

Status: beta. Not tested against a live service.

## Install

```
/plugin marketplace add diegomarcello/data-intel-os
/plugin install ddi-os-mlflow@data-intel-os
```

Details: [installation guide](https://github.com/diegomarcello/data-intel-os/blob/main/INSTALLATION.md).

## Setup and safety

Set `DDI_OS_MLFLOW_URI`. This server has write tools. Keep the permission prompt on for them. MLflow marks its MCP server as experimental.

Never write these values in the repository.
