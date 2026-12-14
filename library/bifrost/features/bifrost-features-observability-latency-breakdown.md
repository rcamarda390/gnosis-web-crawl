---
title: "Latency & Overhead Breakdown"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/latency-breakdown.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Latency & Overhead Breakdown."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-latency-breakdown-2.md
---

# Latency & Overhead Breakdown

> Source: https://docs.getbifrost.ai/features/observability/latency-breakdown.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Latency & Overhead Breakdown.

> Understand where every millisecond of a request goes. A reference for the overhead breakdown shown in the log detail view, with every span bucket explained.

## Overview

Every request Bifrost handles splits into two parts:

```
latency = upstream + overhead
```

* Upstream is time spent waiting on the provider: the network round trip and the provider's own compute. Bifrost cannot make this faster.
* Overhead is Bifrost's own work: parsing the request, converting schemas, running plugins, selecting a key, handing the request between goroutines, and writing the response back.

The Overhead breakdown in the log detail view decomposes that overhead into named buckets, grouped into nine categories, so you can see exactly which part of the pipeline a request spent time in.

> [!NOTE]
>
> The breakdown is populated automatically whenever logging is enabled. There is nothing to configure. See [Built-in Observability](by-subject/bifrost/features/bifrost-features-observability-default.md) for enabling logging.

Overhead breakdown in the log detail view

> [!NOTE]
>
> This same per-component overhead can also be exported as a metric. Enable the opt-in overhead_breakdown_enabled toggle to emit bifrost_overhead_component_microseconds, a histogram that splits Bifrost's overhead by an overhead_component label. That label takes one of the same ten categories described below (serialization, conversion, plugins, middleware, routing for Key selection, processing, networking, streaming for Client delivery, miscellaneous, and other), so the metric and this UI breakdown agree, and summing the components for a given label set reconstructs the scalar bifrost_overhead_latency_microseconds total. See [Prometheus](by-subject/bifrost/features/bifrost-features-observability-prometheus.md) and [OpenTelemetry](by-subject/bifrost/features/bifrost-features-observability-otel.md). The metric is derived from completed trace spans, so like the breakdown here it only populates when tracing is active for the request.

## How it's measured

Each phase of the pipeline is wrapped in a span. A bucket's value is the span's self-time: its own wall-clock duration minus the duration of its direct children. Because a child's time is subtracted from its parent, work is counted exactly once no matter how deeply spans nest, and the buckets never double-count.

```mermaid theme={null}
graph LR
    A[Client request] --> B[Serialization<br/>parse]
    B --> C[Middleware<br/>auth]
    C --> D[Processing<br/>setup + pre-hooks]
    D --> E[Plugins]
    E --> F[Key selection]
    F --> G[Conversion +<br/>Serialization<br/>encode]
    G --> H[Networking<br/>sign + call]
    H --> I[[Upstream<br/>provider]]
    I --> J[Serialization<br/>parse + Conversion]
    J --> K[Processing<br/>post-hooks]
    K --> L[Serialization<br/>encode + Client delivery]
    L --> M[Client response]
```

Two categories are residuals: they account for overhead that is not attributed to any single phase (see The two residuals).

## The categories

The breakdown groups its rows into nine categories. Each table below lists every row in a category by the name shown in the drill-down and what it measures.

## Serialization

JSON parsing and encoding at the edges of the request.

| Name | What it measures |
| - | - |
| Request parse | Decoding the incoming client request body into Bifrost's request struct |
| Request encode | Encoding the provider-shaped request into JSON bytes for the upstream call |
| Response parse | Decoding the provider's raw JSON response into a provider response struct |
| Response encode | Encoding the final Bifrost response back to JSON for the client |

## Conversion

Translating between Bifrost's unified schema and a provider's native shape.

| Name | What it measures |
| - | - |
| Schema conversion | Mapping the unified request/response to and from the provider's native format |
| Stream convert (inbound) | Per-chunk mapping of provider chunks into the unified shape (streaming only) |
| Stream convert (outbound) | Per-chunk mapping of unified chunks into the client's shape (streaming only) |
