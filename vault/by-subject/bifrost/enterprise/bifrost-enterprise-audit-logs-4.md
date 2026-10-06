---
title: "Audit Logs: How Archival Works (cont. 2)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Audit Logs: How Archival Works (cont. 2)."
relates_to: ["bifrost-enterprise-audit-logs", "bifrost-enterprise-audit-logs-3", "bifrost-enterprise-audit-logs-5"]
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Audit Logs: How Archival Works (cont. 2).

## How Archival Works (cont. 2)

A window that contained no events still gets a manifest, with an empty `parts` array — a positive record that the window was examined and held nothing. The absence of a manifest means the window is **not** yet committed, not that it was empty.

#### Delivery Guarantees

| Property | Behavior |
| - | - |
| **Archive-only** | The job never deletes database rows. Retention stays governed by `retention_days`. |
| **At-least-once** | A window commits only after its manifest is durably written, so a crash re-runs the window. Object uploads are retried (3 attempts, exponential backoff), and a window that fails outright is retried on the next pass with the watermark left untouched — archival does not skip ahead past a failure. |
| **Contiguous** | Exactly one window is in flight at a time, so committed windows never skip a gap. |
| **First complete write wins** | Once a window has a manifest, a retry keeps the committed archive as-is. Fields enriched *after* a window was committed are deliberately not re-archived. |
| **No backfill** | On first run a marker records the starting watermark. Audit events written **before** you enabled `object_storage` are never copied to the bucket. |

<Info>
  Unlike the earlier per-flush implementation, archival is **no longer best-effort** — a failed upload is retried rather than logged and dropped, and the watermark will not advance past a window that did not commit. The database nevertheless remains the source of truth: it is what the dashboard, API, export, and HMAC verification read, and it is written independently of whether the bucket is reachable. Object-storage problems delay the archive; they never block audit logging or request handling.
</Info>

#### Tuning

## How Archival Works (cont. 3)

* **`archive_interval`** trades archive freshness against object count. Longer windows mean fewer, larger objects and a longer lag before events reach the bucket; shorter windows mean fresher data and more objects. The job wakes at least hourly regardless, so a window that closes shortly after a tick is not left waiting a full 24h.
* **`archive_max_object_bytes`** bounds peak memory: a part is buffered in memory before upload, so expect roughly **2× this value** per archiving node when `compress` is enabled (compression allocates a second buffer). The 128 MiB default implies a \~256 MiB peak. Raise it for fewer, larger objects on nodes with headroom; lower it on memory-constrained nodes.
* **`archive_grace_period`** rarely needs changing. Raise it if you run with meaningful clock skew across nodes.

## Configuration

<Tabs group="storage-backend">
  <Tab title="S3 / MinIO / R2">
    ```json theme={null}
    {
      "audit_logs": {
        "hmac_key": "env.AUDIT_HMAC_KEY",
        "retention_days": 365,
        "archive_interval": "24h",
        "archive_grace_period": "15m",
        "archive_max_object_bytes": 134217728,
        "object_storage": {
          "type": "s3",
          "bucket": "acme-audit-archive",
          "prefix": "acme-prod",
          "compress": true,
          "region": "us-east-1",
          "access_key_id": "env.AUDIT_S3_KEY",
          "secret_access_key": "env.AUDIT_S3_SECRET"
        }
      }
    }
    ```
  </Tab>

  <Tab title="GCS">
    ```json theme={null}
    {
      "audit_logs": {
        "hmac_key": "env.AUDIT_HMAC_KEY",
        "retention_days": 365,
        "archive_interval": "24h",
        "archive_grace_period": "15m",
        "archive_max_object_bytes": 134217728,
        "object_storage": {
          "type": "gcs",
          "bucket": "acme-audit-archive",
          "prefix": "acme-prod",
          "compress": true,
          "credentials_json": "env.AUDIT_GCS_CREDENTIALS"
        }
      }
    }
    ```
  </Tab>
</Tabs>

#### Object Storage Fields
