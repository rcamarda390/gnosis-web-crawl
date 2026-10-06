---
title: "Audit Logs: Configuration (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Audit Logs: Configuration (cont. 1)."
relates_to: ["bifrost-enterprise-audit-logs", "bifrost-enterprise-audit-logs-4"]
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Audit Logs: Configuration (cont. 1).

## Configuration (cont. 1)

| Field | Type | Required | Description |
| - | - | - | - |
| `type` | string | Yes | Backend type: `s3` or `gcs`. |
| `bucket` | string | Yes | Bucket name. Supports `env.` references. |
| `prefix` | string | No | Configurable base key path; `audit-logs/` is appended under it. Default: `bifrost`. |
| `compress` | boolean | No | Gzip stored objects (objects use a `.jsonl.gz` extension). Default: `false`. |
| `region` | string | No | AWS region (S3). Supports `env.` references. |
| `endpoint` | string | No | Custom S3-compatible endpoint for MinIO/R2. Supports `env.` references. |
| `access_key_id` | string | No | AWS access key ID. Omit to use the default credential chain (instance role, env vars). Requires `secret_access_key`. |
| `secret_access_key` | string | No | AWS secret access key. Supports `env.` references. |
| `session_token` | string | No | STS temporary session token. |
| `role_arn` | string | No | IAM role ARN for STS AssumeRole. |
| `force_path_style` | boolean | No | Path-style URLs (required for MinIO). Default: `false`. |
| `credentials_json` | string | No | GCS service account JSON or file path. Omit to use Application Default Credentials. |
| `project_id` | string | No | GCP project ID override (GCS). |

<Note>
  You can point audit archival at its own dedicated (ideally write-once/locked) bucket, or reuse the same bucket as request `logs_store` with a distinct `prefix`. The `audit-logs/` path segment keeps the two from overlapping.
</Note>

If the object store cannot be reached at startup, Bifrost logs the error and continues **without** archival — audit logging to the database is never blocked by object-storage problems.

## Configuration (cont. 2)

The watermark is persisted, not held in memory, so archival **resumes where it left off** after a restart or an outage: windows that closed while the archiver was down are archived on subsequent passes until it catches up. Nothing is skipped — provided the rows are still in the database, which is what the `retention_days` guidance above protects.

Catch-up is paced, though: each pass enqueues **one** window, and passes run every `archive_interval` (capped at hourly). After a long outage, expect a backlog of *N* windows to take roughly *N* passes to drain — so a multi-day outage with a 24h interval clears at about one window per hour, not all at once.

On shutdown the archiver stops before the object store is released, and an in-flight window is allowed to finish rather than being cancelled, so parts are never left behind without a manifest.

## API Reference

For the exact request and response contract, see the [API Reference](/api-reference).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
