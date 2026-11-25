---
title: "Storage: External PostgreSQL"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/storage.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Storage: External PostgreSQL."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage-4.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/helm/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage: External PostgreSQL.

## External PostgreSQL

Point Bifrost at an existing PostgreSQL instance - RDS, Cloud SQL, Azure Database, or self-managed.

| Parameter | Description | Default |
| - | - | - |
| postgresql.enabled | Must be false | false |
| postgresql.external.enabled | Enable external connection | false |
| postgresql.external.host | Hostname or IP | "" |
| postgresql.external.port | Port | 5432 |
| postgresql.external.user | Username | bifrost |
| postgresql.external.database | Database name | bifrost |
| postgresql.external.sslMode | SSL mode (disable, require, verify-ca, verify-full) | disable |
| postgresql.external.existingSecret | Secret name for the password. Mutually exclusive with passwordCommand. | "" |
| postgresql.external.passwordKey | Key within the secret | "password" |
| postgresql.external.passwordCommand | Command executed by Bifrost to produce the database password on stdout for each new physical connection. Mutually exclusive with existingSecret; set only the executable path or name in command and pass arguments through args. | unset |
| postgresql.external.connMaxLifetime | Maximum lifetime for physical database connections, such as "10m" | unset |

```bash theme={null}
kubectl create secret generic external-postgres-credentials \
  --from-literal=password='your-external-postgres-password'
```

```yaml theme={null}
# external-postgres-values.yaml
image:
  tag: "v1.4.11"

storage:
  mode: postgres

postgresql:
  enabled: false
  external:
    enabled: true
    host: "your-rds-endpoint.us-east-1.rds.amazonaws.com"
    port: 5432
    user: bifrost
    database: bifrost
    sslMode: require
    existingSecret: "external-postgres-credentials"
    passwordKey: "password"

bifrost:
  encryptionKey: "your-32-byte-encryption-key-here"
```

```bash theme={null}
helm install bifrost bifrost/bifrost -f external-postgres-values.yaml
```

For dynamic credentials such as AWS RDS IAM auth tokens, use passwordCommand instead of existingSecret:

## External PostgreSQL (cont. 1)

```yaml theme={null}
postgresql:
  enabled: false
  external:
    enabled: true
    host: "your-rds-endpoint.us-east-1.rds.amazonaws.com"
    port: 5432
    user: bifrost
    database: bifrost
    sslMode: require
    passwordCommand:
      command: aws
      args:
        - rds
        - generate-db-auth-token
        - --hostname
        - your-rds-endpoint.us-east-1.rds.amazonaws.com
        - --port
        - "5432"
        - --region
        - us-east-1
        - --username
        - bifrost
      timeout: 10s
    connMaxLifetime: 10m
```

Test connectivity before installing:

```bash theme={null}
kubectl run pg-test --image=postgres:16-alpine --rm -it --restart=Never -- \
  psql "host=your-rds-endpoint.us-east-1.rds.amazonaws.com dbname=bifrost user=bifrost sslmode=require" \
  -c "SELECT version();"
```

## Separate PostgreSQL for Logs

By default the chart points both stores at the same PostgreSQL connection. Set storage.logsStore.postgres.enabled: true to give the logs store its own external PostgreSQL instance while the config store keeps using the top-level postgresql connection.

Use this when config and logs have different scaling or cost profiles: a small highly-available database for configuration, and a separate instance sized for log write throughput so log traffic never competes with config reads.

> [!NOTE]
>
> This applies only when the logs store resolves to postgres. When storage.logsStore.postgres.enabled is false (the default), every logs-store connection setting falls back to the shared postgresql connection and behavior is unchanged. The whole postgres block is absent from the shipped values.yaml, so when you enable it, set each field you need explicitly. There are no per-field defaults apart from passwordKey.
