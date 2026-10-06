---
title: "Log Exports"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/log-exports.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Log Exports."
relates_to: ["bifrost-enterprise-log-exports-2"]
---

# Log Exports

> Source: https://docs.getbifrost.ai/enterprise/log-exports.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Log Exports.

> Offload Bifrost request and response payloads to S3 or GCS object storage while keeping searchable metadata in the logs database.

Bifrost's log store can be paired with an **object storage** backend (S3 or GCS) so that large request/response payloads are streamed to durable object storage while the logs database (SQLite, Postgres, or ClickHouse) keeps only searchable metadata, indexes, and pointers. This keeps the database small and fast, makes payloads cheap to retain for long periods, and lets you query archived traffic from your own data lake.

## How it works

`object_storage` is **not** a standalone feature. It is a sub-config of `logs_store`:

```
logs_store
├── enabled
├── type            (sqlite | postgres | clickhouse)
├── config          (SQLite path, or Postgres / ClickHouse connection)
├── object_storage              ← S3 or GCS payload offload (optional)
└── object_storage_exclude_fields
```

Retention is configured separately, at `client_config.log_retention_days` - see [Retention policy](#retention-policy) below.

When `logs_store.object_storage` is set:

1. Bifrost writes per-request metadata (timestamps, provider, model, latency, token counts, cost, status, IDs) to the logs database.
2. Large payload fields (request body, response body, streamed chunks, tool call arguments, etc.) are uploaded to the configured bucket under `prefix/`.
3. The database row stores the object key, so the UI and API can fetch the payload on demand.
4. `object_storage_exclude_fields` lets you skip specific fields from offload (for example, when you do not want to retain raw user prompts at all).

Only **S3** and **GCS** are supported today. Azure Blob, local filesystem, and data warehouse destinations are not implemented.

## Amazon S3

#### Required IAM Permissions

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

```json theme={null}
{
  "logs_store": {
    "enabled": true,
    "type": "sqlite",
    "config": {
      "path": "/app/data/logs.db"
    },
    "object_storage": {
      "type": "s3",
      "bucket": "env.AWS_S3_BUCKET",
      "region": "env.AWS_REGION",
      "access_key_id": "env.AWS_ACCESS_KEY_ID",
      "secret_access_key": "env.AWS_SECRET_ACCESS_KEY",
      "prefix": "bifrost/logs",
      "compress": true
    },
    "object_storage_exclude_fields": []
  }
}
```

S3 fields (all values support the `env.<NAME>` indirection to read from environment variables):

## Amazon S3 (cont. 1)

| Field | Required | Notes |
| - | - | - |
| `type` | yes | Must be `"s3"`. |
| `bucket` | yes | Target bucket name. |
| `region` | yes | AWS region, e.g. `us-west-2`. |
| `access_key_id` | conditional | Required for static credentials. Omit when using `role_arn` or the default credential chain (IRSA, instance profile, env). |
| `secret_access_key` | conditional | Pairs with `access_key_id`. |
| `session_token` | optional | For temporary STS credentials. |
| `role_arn` | optional | Assume this role instead of using static keys. |
| `endpoint` | optional | Override for S3-compatible stores (MinIO, Cloudflare R2, Wasabi). |
| `force_path_style` | optional | Set `true` for most S3-compatible endpoints. |
| `prefix` | optional | Object key prefix. Defaults to `bifrost`. |
| `compress` | optional | Gzip payloads before upload. Defaults to `false`. |

A live example is checked in at `examples/configs/withobjectstorages3/config.json`.
