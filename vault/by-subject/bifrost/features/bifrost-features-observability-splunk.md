---
title: "Splunk"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/splunk.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Splunk."
relates_to: ["bifrost-features-observability-splunk-2"]
---

# Splunk

> Source: https://docs.getbifrost.ai/features/observability/splunk.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Splunk.

> Ship Bifrost request traces to Splunk over HTTP Event Collector (HEC) as flattened per-request events plus a derived metric set

<Info>The Splunk connector is available in **Bifrost v2.0.0 and above**.</Info>

<Note>
  The Splunk connector is an **Enterprise** feature. It requires a Bifrost Enterprise license.
</Note>

## Overview

The **Splunk connector** forwards completed Bifrost request traces to Splunk over the [HTTP Event Collector (HEC)](https://docs.splunk.com/Documentation/Splunk/latest/Data/UsetheHTTPEventCollector). It is a hybrid connector that emits two things from the same trace:

* **Events**: one flattened event per LLM request, written to a Splunk **event index**. Each event carries the request's provider, model, status, token counts, cost, latency, attribution, and optionally the prompt/response content.
* **Metrics**: the full Bifrost metric set (requests, tokens, latency, cost, and more), written to a Splunk **metrics index** as HEC metric events.

Use the Splunk connector when Splunk is your system of record and you want LLM traffic searchable in SPL alongside the rest of your operational and security data, without standing up a separate pipeline.

**Key benefits:**

* **One connector, both signals**: searchable events for investigation and drill-down, plus metrics for dashboards and alerting.
* **Native SPL**: events land as flat, top-level fields, so `index=bifrost_llm status=error` works with no field extraction to configure.
* **Cost-aware**: Splunk is priced on ingest volume, and events include prompt/response content by default, so set `disable_content_logging: true` for a leaner metadata-only feed when you don't need the bodies.

<Note>
  This connector targets **Splunk Enterprise / Splunk Cloud via HEC**, not Splunk Observability Cloud. It ships flat events and metrics, and does **not** produce an APM-style trace waterfall. If you need distributed-trace spans in Splunk Observability Cloud, use the [OTel connector](/features/observability/otel) pointed at an OTLP collector instead.
</Note>

***

## How it works

After each request completes, the connector builds one flattened event from the trace's final-attempt span plus trace-level attributes, and derives the metric set. Both are delivered asynchronously over HEC, so they add zero latency to the request path. Events and metrics are batched internally and flushed by size (`batch_max_bytes`) and time (`flush_interval_ms`), then gzipped and POSTed by a small worker pool.

Events go to `POST <endpoint>/services/collector/event`; metrics go to `POST <endpoint>/services/collector` as `metric`-typed HEC events. By default, delivery is fire-and-forget: if Splunk is slow or unreachable, packets are dropped rather than stalling requests. Enable [indexer acknowledgement](#indexer-acknowledgement) for confirmed, at-least-once delivery.

<Note>
  Splunk **event indexes** and **metrics indexes** are different index types and are not interchangeable. You need one of each: an event index for the per-request events and a metrics index for the derived metrics.
</Note>

***

## Prerequisites

Before configuring the connector, set up Splunk:

1. **Enable HEC** and create a token (**Settings → Data inputs → HTTP Event Collector**). The token value is sent as `Authorization: Splunk <token>`.
2. **Create two indexes**: an **event** index (e.g. `bifrost_llm`) and a **metrics** index (e.g. `bifrost_metrics`).
3. **Scope the token** to only these two indexes. Don't leave it unrestricted: an unscoped HEC token can write to any index in the deployment if the token leaks. Use separate tokens for other data producers.

***
