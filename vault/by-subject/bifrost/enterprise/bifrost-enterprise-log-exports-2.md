---
title: "Log Exports: Google Cloud Storage"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/log-exports.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Log Exports: Google Cloud Storage."
relates_to: ["bifrost-enterprise-log-exports", "bifrost-enterprise-log-exports-3"]
---

# Log Exports

> Source: https://docs.getbifrost.ai/enterprise/log-exports.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Log Exports: Google Cloud Storage.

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
| `type` | yes | Must be `"gcs"`. |
| `bucket` | yes | Target bucket name. |
| `credentials_json` | conditional | Service-account JSON (or `env.GCS_KEY` pointing at it). Omit when running on GKE with Workload Identity or any environment where Application Default Credentials work. |
| `credentials` | deprecated | Legacy alias for `credentials_json`. Use `credentials_json` in new configs. |
| `project_id` | optional | Useful when ADC cannot infer the project. |
| `prefix` | optional | Object key prefix. Defaults to `bifrost`. |
| `compress` | optional | Gzip payloads before upload. Defaults to `false`. |

A live example is checked in at `examples/configs/withobjectstoragegcs/config.json`.

## Choosing what stays in the database vs. what is offloaded

By default, every offloadable payload field is uploaded to object storage. `object_storage_exclude_fields` lets you pin specific fields to the **database only**, so they are never written to the bucket. Listed fields are **not dropped** - they continue to live in the logs DB row as before. Everything not listed is offloaded.

Values must be **database column names** (not JSON paths). Common choices:

| Column | Contents |
| - | - |
| `raw_request` | The verbatim provider request body. |
| `raw_response` | The verbatim provider response body. |
| `input_history` | The full conversation sent to the model. |
| `output_message` | The model's primary output message. |

```json theme={null}
{
  "logs_store": {
    "object_storage": { "...": "..." },
    "object_storage_exclude_fields": [
      "raw_request",
      "raw_response"
    ]
  }
}
```

Unknown column names are silently ignored, so a typo will not error - it will just leave that field on the default (offloaded) path. Reference tests covering this behaviour live at `framework/logstore/hybrid_test.go`.

Typical use cases:

* **Data residency**: keep raw prompts and responses inside the DB (which may itself sit inside a controlled VPC) while still benefiting from offload for less sensitive fields.
* **Operational queries**: keep `input_history` in the DB so SQL queries and the UI's search can run against the full conversation without paying an object-fetch round trip.

## Guardrail redaction

When Enterprise guardrail redaction is enabled, object storage receives the same persisted log payload fields that Bifrost logs use. That means redacted fields are offloaded as redacted fields.

For reversible modes such as `logs_only` and `runtime_reversible`, the offloaded payload contains placeholders like `[EMAIL-1]`. The reveal mapping stays with the Bifrost log row and is not written into the offloaded object. If `disable_content_logging` is enabled, Bifrost skips content logging and does not persist reveal data.

For the full mode matrix, see [Guardrail Redaction](/enterprise/guardrails/redaction).

## Retention policy

Bifrost ships a background log cleaner that deletes old logs on a fixed schedule.

## Configuration

Retention is configured on the **client config**, not on `logs_store`. The active key is `client_config.log_retention_days`:

```json theme={null}
{
  "client_config": {
    "log_retention_days": 30
  }
}
```

| Aspect | Value |
| - | - |
| Default | `365` days |
| Minimum | `1` day (enforced by validator) |
| Disable | Set to `0` (cleanup is skipped entirely) |
| Cleanup cadence | Every 24 hours, plus a random jitter of 15-30 minutes |
| Startup behaviour | A cleanup pass runs immediately when Bifrost starts |
| Delete batch size | 100 rows per query |
| Per-pass timeout | 30 minutes |

Source: `framework/logstore/cleaner.go` and `transports/bifrost-http/server/server.go`.
