---
title: "Retries & Fallbacks: Provider retry hints"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/retries-and-fallbacks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Retries & Fallbacks: Provider retry hints."
relates_to:
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks.md
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks-3.md
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks-5.md
---

# Retries & Fallbacks

> Source: https://docs.getbifrost.ai/features/retries-and-fallbacks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Retries & Fallbacks: Provider retry hints.

## Provider retry hints

When a provider says how long to wait before retrying, Bifrost records it on the error as extra_fields.retry_after_ms, in milliseconds. It reads, in this order:

| Source | Format | Sent by |
| - | - | - |
| google.rpc.RetryInfo detail in the error body, including an error event in a stream | duration such as 39s | Gemini, Vertex AI |
| retry-after-ms header | milliseconds | Azure OpenAI |
| Retry-After header | seconds, or an HTTP date | OpenAI, Azure OpenAI, Anthropic, Groq, OpenRouter |

The value is clamped to between 1 second and 5 minutes, and the field is absent when the provider gave no explicit hint. Rate-limit reset headers (x-ratelimit-reset-*, anthropic-ratelimit-*-reset) are not used: they say when each limit refills, not how long a given request must wait.

```json theme={null}
{
  "status_code": 429,
  "error": { "type": "tokens", "code": "rate_limit_exceeded", "message": "Rate limit reached for gpt-4o on tokens per min (TPM)" },
  "extra_fields": { "retry_after_ms": 20000 }
}
```

The same hint is recorded per attempt on the attempt_trail as retry_after_ms, so a key that was rotated away from still shows how long it asked for. The request's final error only carries the answer from the key it ended on.

The hint is informational: Bifrost's own retries still wait according to the backoff formula below.

> [!NOTE]
>
> In Bifrost Enterprise, [Adaptive Routing](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md) uses the hint as how long to hold the refused key out of rotation for later requests, never less than 10 seconds.

## Backoff formula

Backoff applies to same-key retries (transient server 5xx / network errors) and to 429 rate-limit rotations (since account-level quotas can be shared across keys). It is skipped only when rotating away from a permanent per-key failure (credential, quota, model_access, model_gone) to a genuinely different key: a dead key gains nothing from waiting.

```
backoff = min(retry_backoff_initial × 2^attempt, retry_backoff_max) × jitter(0.8–1.2)
```

With the defaults of retry_backoff_initial = 500ms and retry_backoff_max = 5000ms:

| Attempt | Base backoff | With jitter (approx.) |
| - | - | - |
| 1st retry | 500 ms | 400–600 ms |
| 2nd retry | 1000 ms | 800 ms–1.2 s |
| 3rd retry | 2000 ms | 1.6–2.4 s |
| 4th retry | 4000 ms | 3.2–4.8 s |
| 5th+ retry | 5000 ms (capped) | 4–5 s |

## What triggers a retry

| Condition | Retried? | Key rotation? | Backoff before next attempt? |
| - | - | - | - |
| Network error (DNS, connection refused) | Yes | No - same key reused | Yes |
| 5xx server errors (500, 502, 503, 504) | Yes | No - same key reused | Yes |
| Rate limit (429 or rate-limit message pattern) | Yes | Yes - rate-limited key may be retried later in the cycle | Yes - account-level quotas may be shared across keys |
| Rejected credential (401, bare 403, or the provider's own code for a bad key) | Yes | Yes - failing key marked permanently dead for this request | No - waiting can't revive a bad credential |
| Exhausted quota (402, OpenAI insufficient_quota, Anthropic "credit balance") | Yes | Yes - failing key marked permanently dead for this request | No - waiting can't refill an account |
| Model this key cannot reach, or retired model (model_not_found, DeploymentNotFound, model_decommissioned, Bedrock/Google model errors) | Yes | Yes - failing key marked permanently dead for this request; another key may serve the model | No - the key's access does not change by waiting |
| Region block (403 unsupported_country_region_territory, Gemini "User location is not supported", Bedrock "unsupported countries") | Yes | Yes - failing key marked permanently dead for this request; the block may be the key's project or account rather than the gateway | No - the key's location does not change by waiting |
| Request validation error (400/409/413/415/422, or 404 naming a request field) | No | - | - |
| Other 4xx with no recognised signal | No | - | - |
| Plugin-enforced block | No | - | - |
| Cancelled request | No | - | - |
