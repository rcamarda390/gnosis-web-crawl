---
title: "Storage: Embedded PostgreSQL"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/storage.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Storage: Embedded PostgreSQL."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage-3.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/helm/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage: Embedded PostgreSQL.

## Embedded PostgreSQL

The chart can deploy a PostgreSQL instance alongside Bifrost. Good for simple production setups where you don't have an existing database.

| Parameter | Description | Default |
| - | - | - |
| storage.mode | Set to postgres | sqlite |
| postgresql.enabled | Deploy PostgreSQL as a sub-deployment | false |
| postgresql.auth.username | Database user | bifrost |
| postgresql.auth.password | Database password (ignored when existingSecret is set) | bifrost_password |
| postgresql.auth.database | Database name | bifrost |
| postgresql.auth.existingSecret | Name of an existing Kubernetes secret containing the password. When set, the chart skips creating its own secret — both the postgres pod and the Bifrost pod read from this secret. | "" |
| postgresql.auth.passwordKey | Key inside existingSecret that holds the password | "password" |
| postgresql.primary.persistence.size | PVC size for PostgreSQL data | 8Gi |

> [!NOTE]
>
> Ensure the database is created with UTF8 encoding. The embedded PostgreSQL deployment handles this automatically. See [PostgreSQL UTF8 Requirement](https://docs.getbifrost.ai/quickstart/gateway/setting-up.md#postgresql-utf8-requirement) for manual setups.

```yaml theme={null}
# embedded-postgres-values.yaml
image:
  tag: "v1.4.11"

storage:
  mode: postgres

postgresql:
  enabled: true
  auth:
    username: bifrost
    password: "your-secure-postgres-password"
    database: bifrost
  primary:
    persistence:
      enabled: true
      size: 50Gi
    resources:
      requests:
        cpu: 500m
        memory: 1Gi
      limits:
        cpu: 2000m
        memory: 4Gi

bifrost:
  encryptionKey: "your-32-byte-encryption-key-here"
```

```bash theme={null}
helm install bifrost bifrost/bifrost -f embedded-postgres-values.yaml
```

Using an existing secret (Vault, ESO, Sealed Secrets)

## Embedded PostgreSQL (cont. 1)

If you manage secrets externally, set existingSecret instead of providing a plaintext password. The chart will not create its own secret — both the postgres pod (POSTGRES_PASSWORD) and the Bifrost pod (BIFROST_POSTGRES_PASSWORD) mount the password directly from your secret.

```bash theme={null}
# Example: create the secret manually (VSO / ESO would do this automatically)
kubectl create secret generic postgres-credentials \
  --from-literal=password='your-secure-postgres-password'
```

```yaml theme={null}
postgresql:
  enabled: true
  auth:
    username: bifrost
    database: bifrost
    existingSecret: "postgres-credentials"   # your secret name
    passwordKey: "password"                  # key inside the secret
```

Verify the connection from Bifrost:

```bash theme={null}
kubectl exec -it deployment/bifrost -- nc -zv bifrost-postgresql 5432
```
