---
title: "Audit Logs: How Archival Works (cont. 3)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Audit Logs: How Archival Works (cont. 3)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-15.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-17.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Audit Logs: How Archival Works (cont. 3).

## How Archival Works (cont. 3)

* archive_interval trades archive freshness against object count. Longer windows mean fewer, larger objects and a longer lag before events reach the bucket; shorter windows mean fresher data and more objects. The job wakes at least hourly regardless, so a window that closes shortly after a tick is not left waiting a full 24h.
* archive_max_object_bytes bounds peak memory: a part is buffered in memory before upload, so expect roughly 2× this value per archiving node when compress is enabled (compression allocates a second buffer). The 128 MiB default implies a \~256 MiB peak. Raise it for fewer, larger objects on nodes with headroom; lower it on memory-constrained nodes.
* archive_grace_period rarely needs changing. Raise it if you run with meaningful clock skew across nodes.

## Configuration

> [tab] S3 / MinIO / R2
>
> ```json theme={null}
> {
>   "audit_logs": {
>     "hmac_key": "env.AUDIT_HMAC_KEY",
>     "retention_days": 365,
>     "archive_interval": "24h",
>     "archive_grace_period": "15m",
>     "archive_max_object_bytes": 134217728,
>     "object_storage": {
>       "type": "s3",
>       "bucket": "acme-audit-archive",
>       "prefix": "acme-prod",
>       "compress": true,
>       "region": "us-east-1",
>       "access_key_id": "env.AUDIT_S3_KEY",
>       "secret_access_key": "env.AUDIT_S3_SECRET"
>     }
>   }
> }
> ```

> [tab] GCS
>
> ```json theme={null}
> {
>   "audit_logs": {
>     "hmac_key": "env.AUDIT_HMAC_KEY",
>     "retention_days": 365,
>     "archive_interval": "24h",
>     "archive_grace_period": "15m",
>     "archive_max_object_bytes": 134217728,
>     "object_storage": {
>       "type": "gcs",
>       "bucket": "acme-audit-archive",
>       "prefix": "acme-prod",
>       "compress": true,
>       "credentials_json": "env.AUDIT_GCS_CREDENTIALS"
>     }
>   }
> }
> ```

#### Object Storage Fields

## Configuration (cont. 1)

| Field | Type | Required | Description |
| - | - | - | - |
| type | string | Yes | Backend type: s3 or gcs. |
| bucket | string | Yes | Bucket name. Supports env. references. |
| prefix | string | No | Configurable base key path; audit-logs/ is appended under it. Default: bifrost. |
| compress | boolean | No | Gzip stored objects (objects use a .jsonl.gz extension). Default: false. |
| region | string | No | AWS region (S3). Supports env. references. |
| endpoint | string | No | Custom S3-compatible endpoint for MinIO/R2. Supports env. references. |
| access_key_id | string | No | AWS access key ID. Omit to use the default credential chain (instance role, env vars). Requires secret_access_key. |
| secret_access_key | string | No | AWS secret access key. Supports env. references. |
| session_token | string | No | STS temporary session token. |
| role_arn | string | No | IAM role ARN for STS AssumeRole. |
| force_path_style | boolean | No | Path-style URLs (required for MinIO). Default: false. |
| credentials_json | string | No | GCS service account JSON or file path. Omit to use Application Default Credentials. |
| project_id | string | No | GCP project ID override (GCS). |

> [!NOTE]
>
> You can point audit archival at its own dedicated (ideally write-once/locked) bucket, or reuse the same bucket as request logs_store with a distinct prefix. The audit-logs/ path segment keeps the two from overlapping.

If the object store cannot be reached at startup, Bifrost logs the error and continues without archival — audit logging to the database is never blocked by object-storage problems.

The watermark is persisted, not held in memory, so archival resumes where it left off after a restart or an outage: windows that closed while the archiver was down are archived on subsequent passes until it catches up. Nothing is skipped — provided the rows are still in the database, which is what the retention_days guidance above protects.
