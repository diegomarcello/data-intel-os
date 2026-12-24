# ddi-os-postgres

Read-only PostgreSQL access.

Status: beta. Not tested against a live service.

## Install

```
/plugin marketplace add diegomarcello/data-intel-os
/plugin install ddi-os-postgres@data-intel-os
```

Details: [installation guide](https://github.com/diegomarcello/data-intel-os/blob/main/INSTALLATION.md).

## Setup and safety

Set `DDI_OS_POSTGRES_URI`. Use a database role that only has `SELECT`. The restricted mode of the server is not a security boundary.

Never write these values in the repository.
