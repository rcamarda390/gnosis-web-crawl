---
title: "Prometheus: Error Types (cont. 3)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/prometheus.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Prometheus: Error Types (cont. 3)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-prometheus.md
  - by-subject/bifrost/features/bifrost-features-observability-prometheus-4.md
  - by-subject/bifrost/features/bifrost-features-observability-prometheus-6.md
---

# Prometheus

> Source: https://docs.getbifrost.ai/features/observability/prometheus.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Prometheus: Error Types (cont. 3).

## Error Types (cont. 3)

> [!NOTE]
>
> Alarm on _OTHER directly. It means no producer declared a reason and no rule inferred one. The name is the OTel catch-all, matching the error_type label on the MCP metrics. It should be flat at zero; a rise means failures are going unclassified — most likely a new refusal reason was added somewhere without declaring its type — not that a new kind of failure is benign.

#### What the distinction buys you

The same status code means different things depending on who produced it, and error_type is what separates them:

* A 429 is policy_rate_limited when a governance limit refused the request and provider_rate_limited when the upstream did. The first means your own limits are too tight; the second means you need more upstream capacity.
* A 403 is policy_model_blocked when a grant refuses the model and provider_auth_failed when the upstream rejects the key.
* A 503 is bifrost_dropped when Bifrost shed the request under queue pressure and provider_overloaded when the upstream is at capacity.

Classification always prefers what Bifrost knows over what a status code suggests, so a decision Bifrost made itself is never re-attributed to the provider.

The same value is stamped on the provider-attempt span as bifrost.error.type, so trace-based exporters (OpenTelemetry, Datadog) classify identically instead of re-deriving from the raw provider error.type. Pre-dispatch refusals produce no attempt span, so they reach the metrics but not the span.

#### Precision caveats on the inferred values

caller_model_unknown requires HTTP 404 on a request whose only addressable resource is the model: text completion, embedding, speech, transcription, image generation, rerank, count-tokens, and their streaming variants.

Everything else classifies as caller_invalid_request, because its 404 may be about something other than the model:

## Error Types (cont. 4)

* file, batch, video and container operations address that resource directly;
* OCR, image edit/variation and video generation reference a remote source asset (document_url, image.url, input_reference, video_uri);
* chat completions and responses carry file ids, and responses additionally carry previous_response_id, which 404s on its own when stale.

Chat and responses are the notable absence. A wrong model name there lands in caller_invalid_request rather than being distinguished, because a 404 on those requests is genuinely ambiguous. Distinguishing it needs the provider to say so explicitly rather than Bifrost inferring it from a status code — see the per-provider normalization note above. The exact caller_model_not_available is unaffected: it is declared by Bifrost, not inferred, and covers every request type.

The inferred values deliberately do not key off the provider's own error.type / error.code. Those are passed through verbatim and disagree across providers for the same condition — OpenAI sends type="invalid_request_error" with code="model_not_found", Anthropic sends type="not_found_error" and has no code field at all, and Bedrock and Databricks each use their own vocabulary. OpenAI even sends invalid_request_error for a 401. Both fields remain available per-request on the span and in the logs.

Two consequences, both accepted rather than papered over:

* A provider that rejects an unknown model with a 400 lands in caller_invalid_request, not caller_model_unknown. This under-counts rather than mislabelling generic invalid-request traffic as a bad model name.
* Some providers (Vertex) use 404 for *"not found or your project does not have access to it"*, so a permissions problem can land in caller_model_unknown. Separating the two needs per-provider error normalization; the Declared rows above do not depend on it.
