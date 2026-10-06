---
title: "Retries & Fallbacks: Azure streaming errors before output"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/retries-and-fallbacks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Retries & Fallbacks: Azure streaming errors before output."
relates_to: ["bifrost-features-retries-and-fallbacks", "bifrost-features-retries-and-fallbacks-3"]
---

# Retries & Fallbacks

> Source: https://docs.getbifrost.ai/features/retries-and-fallbacks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Retries & Fallbacks: Azure streaming errors before output.

## Azure streaming errors before output

Azure Chat Completions and Responses streams can emit startup metadata before
reporting an error inside an HTTP `200` response. Bifrost buffers recognized
startup events so these errors can reach the existing retry and fallback logic.

* **Chat Completions:** empty-choice annotations, empty deltas, and assistant-role chunks.
* **Responses:** empty `response.created`, `response.in_progress`, `response.queued`,
  and ping events, plus empty assistant-message and output-text-part startup events.

For example, an annotation followed by an assistant-role chunk and a rate-limit
error can trigger recovery. The error does not need to occur at a particular
chunk number. Retry eligibility, retry budgets, and fallback permissions still apply.

When output arrives, Bifrost replays the successful attempt's buffered events in
order and continues streaming. Buffered events from failed attempts are discarded.
Text, reasoning, tool activity, other output, terminal results, and unrecognized
events end startup buffering. Errors after that boundary remain stream errors.
A `content_filter` finish reason remains a terminal response.

Buffering also ends when startup metadata reaches 64 chunks or 256 KiB of
serialized data. Existing request deadlines and stream idle timeouts still apply.
Raw streaming passthrough and Responses retrieval/resumption are excluded.

See Microsoft's [Azure streaming examples](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-streaming)
and [Responses event reference](https://learn.microsoft.com/en-us/rest/api/microsoft-foundry/azureopenai/responses).

## Backoff formula

Backoff applies to **same-key retries** (transient server 5xx / network errors) and to **`429` rate-limit rotations** (since account-level quotas can be shared across keys). It is skipped only when rotating away from a **permanent per-key failure** (`401`/`402`/`403`) to a genuinely different credential — a dead key gains nothing from waiting.

```
backoff = min(retry_backoff_initial × 2^attempt, retry_backoff_max) × jitter(0.8–1.2)
```

With the defaults of `retry_backoff_initial = 500ms` and `retry_backoff_max = 5000ms`:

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
| `5xx` server errors (500, 502, 503, 504) | Yes | No - same key reused | Yes |
| Rate limit (`429` or rate-limit message pattern) | Yes | Yes - rate-limited key may be retried later in the cycle | Yes - account-level quotas may be shared across keys |
| Auth failure (`401`, `403`) | Yes | Yes - failing key marked **permanently dead** for this request | No - waiting can't revive a bad credential |
| Billing failure (`402`) | Yes | Yes - failing key marked **permanently dead** for this request | No - waiting can't revive a bad credential |
| Request validation error (`400`/`404`/`422`/...) | No | - | - |
| Plugin-enforced block | No | - | - |
| Cancelled request | No | - | - |
