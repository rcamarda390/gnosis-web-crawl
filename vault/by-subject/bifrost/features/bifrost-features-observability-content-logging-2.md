---
title: "Content Logging: 3. Per-connector: each connector's own flag"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/content-logging.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Content Logging: 3. Per-connector: each connector's own flag."
relates_to: ["bifrost-features-observability-content-logging", "bifrost-features-observability-content-logging-3"]
---

# Content Logging

> Source: https://docs.getbifrost.ai/features/observability/content-logging.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Content Logging: 3. Per-connector: each connector's own flag.

## 3. Per-connector: each connector's own flag

Every observability connector has an independent `disable_content_logging`, defaulting to `false`. It is **not** inherited from the client setting.

| Connector | Flag | Notes |
| - | - | - |
| [BigQuery](/features/observability/bigquery) | `disable_content_logging` | Gates `input_history` and `output_message`. **`params` and `tools` are written either way.** |
| [Kafka](/features/observability/kafka) | `disable_content_logging` | Strips `gen_ai.input.*` and `gen_ai.output.*` from all spans |
| [Pub/Sub](/features/observability/pubsub) | `disable_content_logging` | Same as Kafka |
| [OpenTelemetry](/features/observability/otel) | `disable_content_logging`, `disable_root_span_content` | The second drops content from the root span only |
| [Datadog](/features/observability/datadog) | `disable_content_logging` | Covers APM spans and LLM Observability payloads |

Captured request headers (`request_headers` on a connector, `client.logging_headers` on the log store) are exported **regardless** of any content flag. Only capture headers you intend to export.

<Warning>
  For a workload where content must not leave the deployment, set `disable_content_logging: true` on the client **and on every configured connector**. Setting only the client flag still exports full content everywhere.
</Warning>

***

## Retaining content in object storage

Disabling content logging normally drops content permanently. `client.retain_content_in_object_storage` offers a middle ground: content is **kept in the object storage bucket but never served back**.

```json theme={null}
{
  "client": {
    "enable_logging": true,
    "disable_content_logging": true,
    "retain_content_in_object_storage": true
  }
}
```

In the UI this is **Retain Content in Object Storage**, under **Logs Settings**. The toggle is disabled unless object storage is configured on the logs store.

When it is on and a request has content logging disabled, either by the global setting or by the `x-bf-disable-content-logging` header, Bifrost:

* writes a **metadata-only database row**, with payload fields and the content preview cleared,
* offloads the **complete payload** to object storage, marked hidden,
* and **never hydrates that payload back** on reads. The Logs UI and the Logs API show metadata only.

The content is readable only by someone with direct access to the storage bucket. That is a different access path, typically governed by your cloud IAM rather than by Bifrost roles. The result is that *retention* and *visibility* become separate decisions.

### Requirements and behavior

| Condition | Result |
| - | - |
| Content logging enabled | Normal behavior; the toggle has no effect |
| Content logging disabled, toggle **off** | Content is dropped entirely |
| Content logging disabled, toggle **on**, object storage configured | Content retained in the bucket, hidden from UI and API |
| Content logging disabled, toggle **on**, **no** object storage | Content is dropped entirely, and Bifrost logs a warning at startup |

***

## Interaction with other features

**Raw byte storage.** `x-bf-store-raw-request-response` only persists raw provider bodies when content logging is on for that request. With content logging off, raw bytes are dropped from the log row even if the header is set.

**Guardrail redaction.** When Enterprise redaction is enabled, redaction runs before persistence and before export, so connectors and object storage receive the redacted or placeholderized values. Reveal mappings stay on the Bifrost log row and are never exported. With `disable_content_logging` enabled, no reveal data is persisted at all. See [Guardrail Redaction](/enterprise/guardrails/redaction).

**Log exports.** Offloaded payloads carry the same fields the log row would have carried. See [Log Exports](/enterprise/log-exports).

***
