---
title: "Prometheus: Error Types (cont. 3)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/prometheus.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Prometheus: Error Types (cont. 3)."
relates_to: ["bifrost-features-observability-prometheus", "bifrost-features-observability-prometheus-4", "bifrost-features-observability-prometheus-6"]
---

# Prometheus

> Source: https://docs.getbifrost.ai/features/observability/prometheus.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Prometheus: Error Types (cont. 3).

## Error Types (cont. 3)

* file, batch, video and container operations address that resource directly;
* OCR, image edit/variation and video generation reference a remote source asset (`document_url`, `image.url`, `input_reference`, `video_uri`);
* chat completions and responses carry file ids, and responses additionally carry `previous_response_id`, which 404s on its own when stale.

Chat and responses are the notable absence. A wrong model name there lands in `caller_invalid_request` rather than being distinguished, because a 404 on those requests is genuinely ambiguous. Distinguishing it needs the provider to say so explicitly rather than Bifrost inferring it from a status code — see the per-provider normalization note above. The exact `caller_model_not_available` is unaffected: it is declared by Bifrost, not inferred, and covers every request type.

The inferred values deliberately do not key off the provider's own `error.type` / `error.code`. Those are passed through verbatim and disagree across providers for the same condition — OpenAI sends `type="invalid_request_error"` with `code="model_not_found"`, Anthropic sends `type="not_found_error"` and has no `code` field at all, and Bedrock and Databricks each use their own vocabulary. OpenAI even sends `invalid_request_error` for a 401. Both fields remain available per-request on the span and in the logs.

Two consequences, both accepted rather than papered over:

* A provider that rejects an unknown model with a **400** lands in `caller_invalid_request`, not `caller_model_unknown`. This under-counts rather than mislabelling generic invalid-request traffic as a bad model name.
* Some providers (Vertex) use 404 for *"not found **or** your project does not have access to it"*, so a permissions problem can land in `caller_model_unknown`. Separating the two needs per-provider error normalization; the **Declared** rows above do not depend on it.

## Overhead Breakdown

`bifrost_overhead_component_microseconds` decomposes the same overhead measured by `bifrost_overhead_latency_microseconds` into per-component histograms. It carries the same base labels as `bifrost_overhead_latency_microseconds` (see [Default Labels](#default-labels)) plus an `overhead_component` label naming the internal component, and shares the same bucket boundaries. Summing every component for a given label set reconstructs the scalar total.

`overhead_component` takes one of a fixed set of ten values. Each rolls the individual pipeline spans up into a category, matching the categories the Bifrost UI's [log-detail overhead breakdown](/features/observability/latency-breakdown) groups into, so the metric and the UI agree:
