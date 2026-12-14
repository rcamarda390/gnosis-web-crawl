---
title: "Latency & Overhead Breakdown: Streaming differences"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/latency-breakdown.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Latency & Overhead Breakdown: Streaming differences."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-latency-breakdown.md
  - by-subject/bifrost/features/bifrost-features-observability-latency-breakdown-2.md
---

# Latency & Overhead Breakdown

> Source: https://docs.getbifrost.ai/features/observability/latency-breakdown.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Latency & Overhead Breakdown: Streaming differences.

## Streaming differences

A streamed response is accounted for differently, because most of its time is spent waiting between chunks rather than doing Bifrost work. Two consequences:

* Provider processing and the Miscellaneous residual are not shown. For a stream, the time between chunks is off-CPU waiting, not Bifrost work, so these two residuals are left out to avoid mislabeling it.
* Per-chunk work still appears in the usual rows. Decoding each chunk shows up in Response parse (Serialization), converting chunks in Stream convert (inbound) and Stream convert (outbound) (Conversion), and writing chunks back to the client in Client write (Client delivery). A stream's numbers therefore read like a unary request's.

## Reading the breakdown

* Compare overhead against upstream first. If a request feels slow but overhead is a thin sliver next to upstream, the time is the provider's, not Bifrost's.
* Look at the largest category. It tells you where Bifrost spent most of its own time on the request, whether that is serialization, plugins, key selection, or networking.
* Drill into a category with View details to see its member rows.
* Other is a fallback for a row that has no assigned category, which is different from the Miscellaneous residual: that residual is measured overhead that belonged to no single phase, whereas Other is a row that exists but has not been filed under a category. Every row Bifrost emits today maps to one of the nine categories, so Other is normally empty.

## Next steps

* [Built-in Observability](by-subject/bifrost/features/bifrost-features-observability-default.md) - Enable logging and explore request traces.
* [Request flow](by-subject/bifrost/architecture/bifrost-architecture-core-request-flow.md) - How a request moves through the core pipeline that these buckets measure.
