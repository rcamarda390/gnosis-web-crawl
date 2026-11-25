---
title: "Log Exports: Amazon S3"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/log-exports.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Log Exports: Amazon S3."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports-3.md
---

# Log Exports

> Source: https://docs.getbifrost.ai/enterprise/log-exports.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Log Exports: Amazon S3.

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

S3 fields (all values support the env.<NAME> indirection to read from environment variables):

## Amazon S3 (cont. 1)

| Field | Required | Notes |
| - | - | - |
| type | yes | Must be "s3". |
| bucket | yes | Target bucket name. |
| region | yes | AWS region, e.g. us-west-2. |
| access_key_id | conditional | Required for static credentials. Omit when using role_arn or the default credential chain (IRSA, instance profile, env). |
| secret_access_key | conditional | Pairs with access_key_id. |
| session_token | optional | For temporary STS credentials. |
| role_arn | optional | Assume this role instead of using static keys. |
| endpoint | optional | Override for S3-compatible stores (MinIO, Cloudflare R2, Wasabi). |
| force_path_style | optional | Set true for most S3-compatible endpoints. |
| prefix | optional | Object key prefix. Defaults to bifrost. |
| compress | optional | Legacy gzip switch, same as "compression": "gzip". Defaults to false. |
| format | optional | json (default) or parquet. See Payload format. |
| compression | optional | none, gzip, snappy or zstd. For json only none and gzip are allowed. Defaults to none for JSON (gzip when compress is true) and snappy for Parquet. |

A live example is checked in at examples/configs/withobjectstorages3/config.json.

## Google Cloud Storage

```json theme={null}
{
  "logs_store": {
    "enabled": true,
    "type": "sqlite",
    "config": {
      "path": "/app/data/logs.db"
    },
    "object_storage": {
      "type": "gcs",
      "bucket": "env.GCS_BUCKET",
      "credentials_json": "env.GCS_KEY",
      "project_id": "env.GCP_PROJECT_ID",
      "prefix": "bifrost/logs",
      "compress": true
    },
    "object_storage_exclude_fields": []
  }
}
```

GCS fields:

| Field | Required | Notes |
| - | - | - |
| type | yes | Must be "gcs". |
| bucket | yes | Target bucket name. |
| credentials_json | conditional | Service-account JSON (or env.GCS_KEY pointing at it). Omit when running on GKE with Workload Identity or any environment where Application Default Credentials work. |
| credentials | deprecated | Legacy alias for credentials_json. Use credentials_json in new configs. |
| project_id | optional | Useful when ADC cannot infer the project. |
| prefix | optional | Object key prefix. Defaults to bifrost. |
| compress | optional | Gzip payloads before upload. Defaults to false. |

A live example is checked in at examples/configs/withobjectstoragegcs/config.json.
