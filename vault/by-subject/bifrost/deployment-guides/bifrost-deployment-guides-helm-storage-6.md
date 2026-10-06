---
title: "Storage: ClickHouse Logs Store (cont. 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/storage.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Storage: ClickHouse Logs Store (cont. 2)."
relates_to: ["bifrost-deployment-guides-helm-storage", "bifrost-deployment-guides-helm-storage-5", "bifrost-deployment-guides-helm-storage-7"]
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/helm/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Storage: ClickHouse Logs Store (cont. 2).

## ClickHouse Logs Store (cont. 2)

| Parameter | Description | Default |
| - | - | - |
| `storage.logsStore.type` | Set to `clickhouse` | `""` |
| `storage.logsStore.clickhouse.host` | ClickHouse host (**required**) | - |
| `storage.logsStore.clickhouse.port` | Port as a string. Defaults by protocol: native `9000` (`9440` TLS), http `8123` (`8443` TLS) | protocol-based |
| `storage.logsStore.clickhouse.database` | Database name | `default` |
| `storage.logsStore.clickhouse.username` | ClickHouse user | - |
| `storage.logsStore.clickhouse.password` | ClickHouse password (supports `env.` prefix) | - |
| `storage.logsStore.clickhouse.protocol` | Wire protocol: `native` or `http` | `native` |
| `storage.logsStore.clickhouse.secure` | Enable TLS | `false` |
| `storage.logsStore.clickhouse.dialTimeout` | Connection dial timeout in milliseconds | `10000` |
| `storage.logsStore.clickhouse.cluster` | Optional cluster name; runs DDL `ON CLUSTER` with replicated engines | `""` |

<Note>
  With ClickHouse, the table **TTL** comes from `logs_store.retention_days`, which the chart does not expose yet. Set it in `config.json` directly if you need ClickHouse to expire rows on its own. Background log cleanup is controlled separately by `bifrost.client.logRetentionDays`. The PostgreSQL-only `matviewRefreshInterval` and `matviewRefreshTimeout` settings have no effect on ClickHouse.
</Note>

***

## Object Storage for Logs

Offload large request/response payloads from the database to S3 or GCS. The DB retains only lightweight index records; payloads are fetched on demand.

## AWS S3

**Required IAM permissions**

The IAM user or role needs the following permissions on your bucket:

```json theme={null}
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "BucketAccess",
      "Effect": "Allow",
      "Action": ["s3:ListBucket"],
      "Resource": "arn:aws:s3:::bifrost-logs"
    },
    {
      "Sid": "ObjectAccess",
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject",
        "s3:DeleteObject",
        "s3:PutObjectTagging",
        "s3:GetObjectTagging"
      ],
      "Resource": "arn:aws:s3:::bifrost-logs/*"
    }
  ]
}
```

```bash theme={null}
kubectl create secret generic s3-credentials \
  --from-literal=access-key-id='AKIAIOSFODNN7EXAMPLE' \
  --from-literal=secret-access-key='wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY'
```

```yaml theme={null}
storage:
  logsStore:
    objectStorageExcludeFields:
      - output_message
    objectStorage:
      enabled: true
      type: s3
      bucket: "bifrost-logs"
      prefix: "bifrost"
      compress: true           # gzip compression

      # S3 configuration
      region: us-east-1
      accessKeyId: "env.S3_ACCESS_KEY_ID"
      secretAccessKey: "env.S3_SECRET_ACCESS_KEY"
      # endpoint: ""           # Custom endpoint for MinIO / Cloudflare R2
      # forcePathStyle: false  # Set true for MinIO

bifrost:
  # inject S3 credentials as env vars
  providerSecrets:
    s3-access-key:
      existingSecret: "s3-credentials"
      key: "access-key-id"
      envVar: "S3_ACCESS_KEY_ID"
    s3-secret-key:
      existingSecret: "s3-credentials"
      key: "secret-access-key"
      envVar: "S3_SECRET_ACCESS_KEY"
```

## AWS S3 (cont. 1)

`storage.logsStore.objectStorageExcludeFields` keeps selected LLM log payload fields in Postgres while still offloading the rest to object storage. Use DB payload field names such as `output_message`, `input_history`, `raw_request`, or `raw_response`. MCP logs always offload the full tool log and keep dashboard/table fields plus a 200-character input preview in Postgres.

**Using IAM role (IRSA / instance profile) instead of static keys:**

```yaml theme={null}
storage:
  logsStore:
    objectStorage:
      enabled: true
      type: s3
      bucket: "bifrost-logs"
      region: us-east-1
      # No accessKeyId / secretAccessKey - uses SDK default chain
      roleArn: "arn:aws:iam::123456789012:role/BifrostS3Role"
```
