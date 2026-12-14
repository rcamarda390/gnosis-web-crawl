---
title: "Content Logging: 4. Per-request: x-bf-disable-content-logging"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/content-logging.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Content Logging: 4. Per-request: x-bf-disable-content-logging."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-content-logging.md
  - by-subject/bifrost/features/bifrost-features-observability-content-logging-2.md
  - by-subject/bifrost/features/bifrost-features-observability-content-logging-4.md
---

# Content Logging

> Source: https://docs.getbifrost.ai/features/observability/content-logging.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Content Logging: 4. Per-request: x-bf-disable-content-logging.

## 4. Per-request: x-bf-disable-content-logging

Overrides the client, virtual key and project settings for a single request, in either direction: true suppresses content for a request that would otherwise be logged, false captures content while the client, key or project setting has turned it off.

Per-request overrides are off by default. Enable client.allow_per_request_content_storage_override first. While it is off, the header is ignored, and the client setting, overridden by the virtual key's own setting and then by the project's when they have one, is authoritative.

See [Request Options](by-subject/bifrost/providers/bifrost-providers-request-options.md) for headers, context keys, and SDK examples.

## 5. Per-connector: each connector's own flag

Every observability connector has an independent disable_content_logging, defaulting to false. It is not inherited from the client setting. A virtual key or project with disable_content_logging: true tightens it for that traffic. Nothing on a key or project can loosen it: a project with false only lifts a key's tightening. Maxim has no content flag of its own and applies a key's or project's off to Agent Gateway traces only.

| Connector | Flag | Notes |
| - | - | - |
| [BigQuery](by-subject/bifrost/features/bifrost-features-observability-bigquery.md) | disable_content_logging | Gates input_history and output_message. params and tools are written either way. |
| [Kafka](by-subject/bifrost/features/bifrost-features-observability-kafka.md) | disable_content_logging | Strips gen_ai.input.* and gen_ai.output.* from all spans |
| [Pub/Sub](by-subject/bifrost/features/bifrost-features-observability-pubsub.md) | disable_content_logging | Same as Kafka |
| [OpenTelemetry](by-subject/bifrost/features/bifrost-features-observability-otel.md) | disable_content_logging, disable_root_span_content | The second drops content from the root span only |
| [Datadog](by-subject/bifrost/features/bifrost-features-observability-datadog.md) | disable_content_logging | Covers APM spans and LLM Observability payloads |

Captured request headers (request_headers on a connector, client.logging_headers on the log store) are exported regardless of any content flag. Only capture headers you intend to export.

## 5. Per-connector: each connector's own flag (cont. 1)

> [!WARNING]
>
> For a workload where content must not leave the deployment, set disable_content_logging: true on the client and on every configured connector. Setting only the client flag still exports full content everywhere. Three layers can still put content back into the log store: a virtual key with disable_content_logging: false, a project with disable_content_logging: false, and the x-bf-disable-content-logging: false header while client.allow_per_request_content_storage_override is on. Audit your virtual keys and projects for false and keep per-request overrides off. client.retain_content_in_object_storage keeps the full payload of every content-disabled request in the object storage bucket. If content must not be persisted at all, set it to false. If content may be retained but must not leave the deployment, it can stay on only with that bucket inside the approved deployment boundary.
