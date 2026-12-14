---
title: "Prometheus: Error Types"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/prometheus.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Prometheus: Error Types."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-prometheus.md
  - by-subject/bifrost/features/bifrost-features-observability-prometheus-3.md
  - by-subject/bifrost/features/bifrost-features-observability-prometheus-5.md
---

# Prometheus

> Source: https://docs.getbifrost.ai/features/observability/prometheus.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Prometheus: Error Types.

## Error Types

bifrost_error_requests_total carries two error dimensions. status_code is the status the failure resolves to — the caller's status over HTTP, including the 500s Bifrost raises internally, but not for an error delivered inside an already-committed stream, where the caller saw a 200 and the error arrived in the event body. error_type is the normalized interpretation: a closed, low-cardinality vocabulary that answers whose fault was it, which is what alarms actually need.

> [!NOTE]
>
> Before Bifrost 2.2.2, a failure Bifrost raised itself — a request-conversion error, or an empty or unparseable provider response — carried no status of its own and was labelled status_code="unknown", even though the caller received a 500. 5xx dashboards and alerts under-counted these. They are now labelled status_code="500"; repoint anything keyed on status_code="unknown", which is no longer emitted on this path.

Values are prefixed by fault domain, so a success-rate alarm that should ignore caller mistakes is one clause rather than a list of reasons that grows over time:

```promql theme={null}
# Failure rate, excluding faults the caller caused
sum(rate(bifrost_error_requests_total{error_type!~"caller_.*"}[5m]))
  / sum(rate(bifrost_upstream_requests_total[5m]))

# What are callers getting wrong, and which teams
sum by (error_type, team_name, model) (rate(bifrost_error_requests_total{error_type=~"caller_.*"}[5m]))

# Our policy refusals vs the upstream's
sum by (error_type) (rate(bifrost_error_requests_total{error_type=~"policy_.*|provider_.*"}[5m]))
```

#### Vocabulary

## Error Types (cont. 1)

The set is closed, so this list is exhaustive. Declared values are stated by the code that produced the failure — it knew the reason, so there is no guessing. Inferred values are derived from the upstream's status code, because a provider's own error vocabulary cannot be trusted to mean the same thing twice. Three values are both. caller_cancelled and provider_timeout are named by the code that recognises them and are also implied by status 499 and 504. bifrost_internal is named on the paths that recognise themselves and is otherwise the fallback for a Bifrost-origin failure that named nothing.

## Error Types (cont. 2)

| error_type | Meaning | Precision |
| - | - | - |
| caller_model_not_available | No configured key serves the requested model | Declared |
| caller_model_unknown | The provider rejected the model name | Inferred |
| caller_invalid_request | Malformed or unsatisfiable request (4xx) | Inferred |
| caller_cancelled | The caller hung up before the response completed | Declared or Inferred (status 499) |
| policy_model_blocked | The grant does not permit this model on this provider | Declared |
| policy_provider_blocked | The grant does not permit this provider | Declared |
| policy_access_denied | No credential was presented where one is required, the credential did not resolve, or the grant refuses the caller | Declared |
| policy_budget_exceeded | A configured budget is spent | Declared |
| policy_rate_limited | A configured governance limit refused the request | Declared |
| policy_tool_blocked | The grant does not permit this MCP tool | Declared |
| provider_auth_failed | The upstream rejected the credential (401/403) | Inferred |
| provider_billing | The upstream account cannot pay (402) | Inferred |
| provider_rate_limited | The upstream rate-limited us (429) | Inferred |
| provider_overloaded | The upstream is at capacity (503, Anthropic's 529) | Inferred |
| provider_server_error | The upstream failed (other 5xx) | Inferred |
| provider_timeout | The upstream did not answer in time | Declared or Inferred (status 504) |
| provider_connection_failed | The connection never established (DNS, refused, TLS) | Declared |
| provider_credentials_exhausted | Every key in the pool returned a permanent per-key error | Declared |
| bifrost_dropped | Request shed because the provider queue was full | Declared |
| bifrost_internal | Bifrost failed for a reason of its own | Declared or Inferred (fallback) |
| _OTHER | No rule matched | — |
