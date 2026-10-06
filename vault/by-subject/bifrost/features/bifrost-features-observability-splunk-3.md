---
title: "Splunk: Configuration reference"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/splunk.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Splunk: Configuration reference."
relates_to: ["bifrost-features-observability-splunk", "bifrost-features-observability-splunk-2", "bifrost-features-observability-splunk-4"]
---

# Splunk

> Source: https://docs.getbifrost.ai/features/observability/splunk.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Splunk: Configuration reference.

## Configuration reference

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| `endpoint` | `string` | ✅ | - | HEC base URL, e.g. `https://localhost:8088`. Do not include the `/services/collector` path. |
| `token` | `string \| SecretVar` | ✅ | - | HEC token, sent as `Authorization: Splunk <token>`. Supports `env.VAR_NAME`. |
| `events_index` | `string` | Events only | - | Splunk **event** index for per-request events. Required when `enable_events` is true. |
| `metrics_index` | `string` | Metrics only | - | Splunk **metrics** index for derived metrics. Required when `enable_metrics` is true. |
| `source` | `string` | ❌ | `bifrost` | HEC `source` field on every event and metric. |
| `sourcetype` | `string` | ❌ | `bifrost:llm` | HEC `sourcetype` for events (metrics use `bifrost:metric`). Drives field extraction, so keep it stable. |
| `host` | `string` | ❌ | server hostname | HEC `host` field. |
| `enable_events` | `boolean` | ❌ | `true` | Emit one flattened event per request to the event index. |
| `enable_metrics` | `boolean` | ❌ | `true` | Derive and emit the metric set to the metrics index. |
| `disable_content_logging` | `boolean` | ❌ | `false` | Strip request/response content from events. See [Controlling exported content](#controlling-exported-content). |
| `ca_cert` | `string \| SecretVar` | ❌ | - | PEM-encoded CA certificate to verify the HEC server's TLS cert. Omit to use the system CA pool. Supports `env.VAR_NAME`. See [TLS](#tls). |
| `insecure_skip_verify` | `boolean` | ❌ | `false` | Disable TLS certificate verification. **Development or isolated environments only**; production should trust the endpoint via `ca_cert` instead. See [TLS](#tls). |
| `custom_fields` | `object` | ❌ | - | Static key/value fields added to every event and metric. |

## Configuration reference (cont. 1)

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| `request_headers` | `string[]` | ❌ | - | Request-header name patterns to capture onto events. **Use an explicit allowlist of exact header names.** Wildcards (`x-custom-*`, `*`) are supported but can capture credentials such as `Authorization`, so use them only after reviewing every matching header. |
| `batch_max_bytes` | `integer` | ❌ | `524288` | Flush a HEC batch once its concatenated bodies reach this many bytes. |
| `flush_interval_ms` | `integer` | ❌ | `1000` | Maximum time buffered events wait before a flush. |
| `post_workers` | `integer` | ❌ | `4` | Concurrent HEC poster goroutines (capped at 64). |
| `indexer_ack` | `boolean` | ❌ | `false` | Enable HEC indexer acknowledgement for confirmed delivery. Set this when the HEC token has acknowledgement enabled. See [Indexer acknowledgement](#indexer-acknowledgement). |
| `ack_poll_interval_ms` | `integer` | ❌ | `1000` | How often to poll Splunk for acknowledgement. Only used when `indexer_ack` is true. |
| `ack_timeout_ms` | `integer` | ❌ | `30000` | How long an unacknowledged batch waits before the client resends it. Only used when `indexer_ack` is true. |
| `max_ack_attempts` | `integer` | ❌ | `3` | Maximum POST attempts per batch before it is dropped. Only used when `indexer_ack` is true. |

<Note>
  Events and metrics are independent. Run **metrics-only** by setting `enable_events: false` (then `events_index` is not required), or **events-only** with `enable_metrics: false` (then `metrics_index` is not required). At least one of the two must be enabled.
</Note>

***
