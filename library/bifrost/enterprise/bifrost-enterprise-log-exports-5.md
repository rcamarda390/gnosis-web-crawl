---
title: "Log Exports: Choosing what stays in the database vs. what is offloaded"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/log-exports.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Log Exports: Choosing what stays in the database vs. what is offloaded."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports-4.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports-6.md
---

# Log Exports

> Source: https://docs.getbifrost.ai/enterprise/log-exports.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Log Exports: Choosing what stays in the database vs. what is offloaded.

## Choosing what stays in the database vs. what is offloaded

By default, every offloadable payload field is uploaded to object storage. object_storage_exclude_fields lets you pin specific fields to the database only, so they are never written to the bucket. Listed fields are not dropped - they continue to live in the logs DB row as before. Everything not listed is offloaded.

Values must be database column names (not JSON paths). Common choices:

| Column | Contents |
| - | - |
| raw_request | The verbatim provider request body. |
| raw_response | The verbatim provider response body. |
| input_history | The full conversation sent to the model. |
| output_message | The model's primary output message. |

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

Unknown column names are silently ignored, so a typo will not error - it will just leave that field on the default (offloaded) path. Reference tests covering this behaviour live at framework/logstore/hybrid_test.go.

Typical use cases:

* Data residency: keep raw prompts and responses inside the DB (which may itself sit inside a controlled VPC) while still benefiting from offload for less sensitive fields.
* Operational queries: keep input_history in the DB so SQL queries and the UI's search can run against the full conversation without paying an object-fetch round trip.

## Excluding request types

object_storage_exclude_request_types keeps every log of the listed request types out of the bucket. Use it for traffic you do not need in your data lake, such as model listing calls. Those logs are still written to the logs DB in full, so they keep showing up in the UI and API.

Values are request type names as they appear in the log object field, for example list_models, embedding, chat_completion or chat_completion_stream. Streaming and non-streaming variants are separate types, so list both if you want to exclude both.

```json theme={null}
{
  "logs_store": {
    "object_storage": { "...": "..." },
    "object_storage_exclude_request_types": ["list_models"]
  }
}
```

Hidden logs are the exception. If content logging is disabled and retain_content_in_object_storage is on, logs of an excluded request type are still offloaded as hidden content, so that content stays out of the DB.

> [!NOTE]
>
> This is not the same as client.hidden_request_types. That setting hides request types from the logs view, dashboard, and log read APIs. It does not change what is written to the DB or uploaded to object storage.

## Guardrail redaction

When Enterprise guardrail redaction is enabled, object storage receives the same persisted log payload fields that Bifrost logs use. That means redacted fields are offloaded as redacted fields.

For reversible modes such as logs_only and runtime_reversible, the offloaded payload contains placeholders like [EMAIL-1]. The reveal mapping stays with the Bifrost log row and is not written into the offloaded object. If disable_content_logging is enabled, Bifrost skips content logging and does not persist reveal data.

For the full mode matrix, see [Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md).

## Retention policy

Bifrost ships a background log cleaner that deletes old logs on a fixed schedule.

## Configuration

Retention is configured on the client config, not on logs_store. The active key is client_config.log_retention_days:

```json theme={null}
{
  "client_config": {
    "log_retention_days": 30
  }
}
```

| Aspect | Value |
| - | - |
| Default | 365 days |
| Minimum | 1 day (enforced by validator) |
| Disable | Set to 0 (cleanup is skipped entirely) |
| Cleanup cadence | 24 hours after each pass finishes, plus a random jitter of 15-30 minutes |
| Startup behaviour | A cleanup pass runs immediately when Bifrost starts |
| Delete batch size | 5,000 rows per query |
| Per-pass timeout | 6 hours |

Source: framework/logstore/cleaner.go and transports/bifrost-http/server/server.go.
