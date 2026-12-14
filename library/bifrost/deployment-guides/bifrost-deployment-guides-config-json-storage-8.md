---
title: "Storage: Object Storage for Logs"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Storage: Object Storage for Logs."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-7.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-9.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Storage: Object Storage for Logs.

## Object Storage for Logs

Offload LLM request/response logs and MCP tool logs from the database to S3, GCS, or Azure Blob Storage. The database retains lightweight index records and fetches full payloads on demand. For MCP logs, the full tool log is stored in object storage and the database keeps dashboard/table fields plus a 200-character input preview.

#### AWS S3

Required IAM permissions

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
    "type": "postgres",
    "config": { "...": "..." },
    "object_storage": {
      "type": "s3",
      "bucket": "env.S3_BUCKET",
      "prefix": "bifrost",
      "compress": true,
      "region": "us-east-1",
      "access_key_id": "env.S3_ACCESS_KEY_ID",
      "secret_access_key": "env.S3_SECRET_ACCESS_KEY"
    }
  }
}
```

IAM role (instance profile / IRSA) - omit access_key_id and secret_access_key:

```json theme={null}
{
  "object_storage": {
    "type": "s3",
    "bucket": "bifrost-logs",
    "region": "us-east-1",
    "compress": true,
    "role_arn": "arn:aws:iam::123456789012:role/BifrostS3Role"
  }
}
```

## Object Storage for Logs (cont. 1)

| Field | Description |
| - | - |
| id | Names this bucket on the log rows it holds. Required when object_storage_peers is set (see below) |
| bucket | S3 bucket name (supports env. prefix) |
| prefix | Key prefix for stored objects (default: "bifrost") |
| compress | Legacy gzip switch, same as "compression": "gzip" (default: false) |
| format | Payload object format: json (default) or parquet (S3 and Azure). See [Log exports](by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md) |
| compression | none, gzip, snappy or zstd. JSON allows none or gzip (whole object); Parquet uses it as the page codec (default snappy) |
| region | AWS region |
| access_key_id | AWS access key ID (omit for default credential chain) |
| secret_access_key | AWS secret access key |
| session_token | STS temporary credentials session token |
| role_arn | IAM role ARN for STS AssumeRole |
| endpoint | Custom endpoint for MinIO / Cloudflare R2 |
| force_path_style | Use path-style URLs (required for MinIO, default: false) |
