---
title: "Content Logging"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/content-logging.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Content Logging."
relates_to: ["bifrost-features-observability-content-logging-2"]
---

# Content Logging

> Source: https://docs.getbifrost.ai/features/observability/content-logging.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Content Logging.

> Control which parts of a request and response are persisted, where they land, and who can read them back

## Overview

Bifrost records two kinds of information about every request. **Metadata** covers model, provider, token counts, cost, latency, status, and governance attribution. **Content** is the actual prompts, completions, and tool traffic.

Metadata is what dashboards, budgets, and alerts run on. Content is what makes a log useful for debugging, and what compliance regimes care about. Bifrost lets you keep the first without the second.

<Note>
  There is no single switch. Content is stripped **independently at each destination**, from that destination's own setting. A log store with content disabled says nothing about what your BigQuery table or Datadog spans contain. This page covers how the layers compose.
</Note>

***

## What counts as content

Broadly, anything derived from the request or response body:

| Category | Examples |
| - | - |
| **Messages** | Chat history, prompt text for completions, response messages with role attribution |
| **Tool traffic** | Tool definitions (names, descriptions, parameter schemas), tool call arguments, tool results |
| **Parameters** | Temperature, `max_tokens`, stop sequences, and other request parameters |
| **Modality payloads** | Embedding inputs, transcription audio, speech text, image prompts |
| **Reasoning** | Reasoning traces and refusal content, when the provider returns them |
| **Raw bytes** | Verbatim provider request/response bodies, when `x-bf-store-raw-request-response` is used |

<Warning>
  The categories each destination actually strips are **not identical**. A setting that removes messages may leave tool definitions or request parameters in place. Check the destination-specific notes below before treating a flag as a guarantee.
</Warning>

Attribution identifiers (user ID, team, customer, business unit, virtual key) are **metadata**, not content. They are never removed by a content setting. If end-user identifiers are sensitive in your deployment, treat that as a separate concern.

***

## Where content can land

| Destination | Governed by |
| - | - |
| **Log store** (Postgres / SQLite / ClickHouse row) | `client.disable_content_logging` |
| **Object storage** (offloaded log payloads) | `client.disable_content_logging` + `client.retain_content_in_object_storage` |
| **Logs UI and Logs API** | Whatever the log store holds, plus the hidden-content gate |
| **Observability connectors** (BigQuery, Kafka, Pub/Sub, OpenTelemetry, Datadog) | Each connector's own `disable_content_logging` |
| **Metrics** (Prometheus, Datadog metrics, OTLP metrics) | Never carry content. Counters, histograms, and dimension tags only |

***

## 1. Global: `client.disable_content_logging`

The default for the Bifrost log store. Set it to `true` and log rows keep metadata only.

```json theme={null}
{
  "client": {
    "enable_logging": true,
    "disable_content_logging": true
  }
}
```

This governs **the log store only**. It has no effect on observability connectors.

## 2. Per-request: `x-bf-disable-content-logging`

Overrides the global setting for a single request, in either direction: `true` suppresses content for a request that would otherwise be logged, `false` captures content while the global setting is `true`.

Per-request overrides are **off by default**. Enable `client.allow_per_request_content_storage_override` first. While it is off, the header is ignored and the global setting is authoritative.

See [Request Options](/providers/request-options#disable-content-logging-per-request) for headers, context keys, and SDK examples.
