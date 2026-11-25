---
title: "Storage: Separate PostgreSQL for Logs (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/storage.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Storage: Separate PostgreSQL for Logs (cont. 1)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage-3.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage-5.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/helm/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage: Separate PostgreSQL for Logs (cont. 1).

## Separate PostgreSQL for Logs (cont. 1)

| Parameter | Description | Default |
| - | - | - |
| storage.logsStore.postgres.enabled | Point the logs store at a separate PostgreSQL instance | false |
| storage.logsStore.postgres.host | Hostname or IP of the logs database. Required when enabled is true. | unset |
| storage.logsStore.postgres.port | Port. Integer, or an env.VAR_NAME string. | unset |
| storage.logsStore.postgres.user | Username | unset |
| storage.logsStore.postgres.database | Database name | unset |
| storage.logsStore.postgres.sslMode | disable, allow, prefer, require, verify-ca, verify-full | unset |
| storage.logsStore.postgres.password | Plaintext password. Prefer existingSecret. | unset |
| storage.logsStore.postgres.existingSecret | Secret holding the password. Takes precedence over password, and is mounted as BIFROST_LOGS_POSTGRES_PASSWORD. | unset |
| storage.logsStore.postgres.passwordKey | Key within the secret | "password" |
| storage.logsStore.postgres.passwordCommand | Command executed by Bifrost to produce the password on stdout, for dynamic credentials such as RDS IAM auth | unset |
| storage.logsStore.postgres.connMaxLifetime | Maximum lifetime for physical connections, such as "10m" | unset |

```bash theme={null}
kubectl create secret generic postgres-credentials \
  --from-literal=password='your-config-db-password'

kubectl create secret generic logs-postgres-credentials \
  --from-literal=password='your-logs-db-password'
```

## Separate PostgreSQL for Logs (cont. 2)

```yaml theme={null}
# split-postgres-values.yaml
image:
  tag: "v1.4.11"

storage:
  mode: postgres
  logsStore:
    type: postgres
    maxIdleConns: 10
    maxOpenConns: 200
    postgres:
      enabled: true
      host: "logs-db.example.com"
      port: 5432
      user: bifrost
      database: bifrost_logs
      sslMode: require
      existingSecret: "logs-postgres-credentials"
      passwordKey: "password"

# config store keeps using this connection
postgresql:
  enabled: false
  external:
    enabled: true
    host: "config-db.example.com"
    port: 5432
    user: bifrost
    database: bifrost_config
    sslMode: require
    existingSecret: "postgres-credentials"
    passwordKey: "password"

bifrost:
  encryptionKey: "your-32-byte-encryption-key-here"
```

```bash theme={null}
helm install bifrost bifrost/bifrost -f split-postgres-values.yaml
```

For dynamic credentials on the logs database, use passwordCommand instead of existingSecret:

```yaml theme={null}
storage:
  logsStore:
    postgres:
      enabled: true
      host: "logs-db.example.com"
      port: 5432
      user: bifrost
      database: bifrost_logs
      sslMode: require
      passwordCommand:
        command: aws
        args:
          - rds
          - generate-db-auth-token
          - --hostname
          - logs-db.example.com
          - --port
          - "5432"
          - --region
          - us-east-1
          - --username
          - bifrost
        timeout: 10s
      connMaxLifetime: 10m
```
