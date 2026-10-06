---
title: "Prometheus: Error Types (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/prometheus.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Prometheus: Error Types (cont. 1)."
relates_to: ["bifrost-features-observability-prometheus", "bifrost-features-observability-prometheus-3", "bifrost-features-observability-prometheus-5"]
---

# Prometheus

> Source: https://docs.getbifrost.ai/features/observability/prometheus.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Prometheus: Error Types (cont. 1).

## Error Types (cont. 1)

| `error_type` | Meaning | Precision |
| - | - | - |
| `caller_model_not_available` | No configured key serves the requested model | Declared |
| `caller_model_unknown` | The provider rejected the model name | Inferred |
| `caller_invalid_request` | Malformed or unsatisfiable request (4xx) | Inferred |
| `caller_cancelled` | The caller hung up before the response completed | Declared or Inferred (status 499) |
| `policy_model_blocked` | The grant does not permit this model on this provider | Declared |
| `policy_provider_blocked` | The grant does not permit this provider | Declared |
| `policy_access_denied` | The credential did not resolve, or the grant refuses the caller | Declared |
| `policy_budget_exceeded` | A configured budget is spent | Declared |
| `policy_rate_limited` | A configured governance limit refused the request | Declared |
| `policy_tool_blocked` | The grant does not permit this MCP tool | Declared |
| `provider_auth_failed` | The upstream rejected the credential (401/403) | Inferred |
| `provider_billing` | The upstream account cannot pay (402) | Inferred |
| `provider_rate_limited` | The upstream rate-limited us (429) | Inferred |
| `provider_overloaded` | The upstream is at capacity (503, Anthropic's 529) | Inferred |
| `provider_server_error` | The upstream failed (other 5xx) | Inferred |
| `provider_timeout` | The upstream did not answer in time | Declared or Inferred (status 504) |
| `provider_connection_failed` | The connection never established (DNS, refused, TLS) | Declared |
| `provider_credentials_exhausted` | Every key in the pool returned a permanent per-key error | Declared |
| `bifrost_dropped` | Request shed because the provider queue was full | Declared |
| `bifrost_internal` | Bifrost failed for a reason of its own | Declared or Inferred (fallback) |
| `_OTHER` | No rule matched | — |

## Error Types (cont. 2)

<Note>
  **Alarm on `_OTHER` directly.** It means no producer declared a reason and no rule inferred one. The name is the OTel catch-all, matching the `error_type` label on the MCP metrics. It should be flat at zero; a rise means failures are going unclassified — most likely a new refusal reason was added somewhere without declaring its type — not that a new kind of failure is benign.
</Note>

#### What the distinction buys you

The same status code means different things depending on who produced it, and `error_type` is what separates them:

* A **429** is `policy_rate_limited` when a governance limit refused the request and `provider_rate_limited` when the upstream did. The first means your own limits are too tight; the second means you need more upstream capacity.
* A **403** is `policy_model_blocked` when a grant refuses the model and `provider_auth_failed` when the upstream rejects the key.
* A **503** is `bifrost_dropped` when Bifrost shed the request under queue pressure and `provider_overloaded` when the upstream is at capacity.

Classification always prefers what Bifrost knows over what a status code suggests, so a decision Bifrost made itself is never re-attributed to the provider.

The same value is stamped on the provider-attempt span as `bifrost.error.type`, so trace-based exporters (OpenTelemetry, Datadog) classify identically instead of re-deriving from the raw provider `error.type`. Pre-dispatch refusals produce no attempt span, so they reach the metrics but not the span.

#### Precision caveats on the inferred values

`caller_model_unknown` requires HTTP **404** on a request whose only addressable resource is the model: text completion, embedding, speech, transcription, image generation, rerank, count-tokens, and their streaming variants.

Everything else classifies as `caller_invalid_request`, because its 404 may be about something other than the model:
