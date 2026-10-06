---
title: "Retries & Fallbacks: How retries and fallbacks work together"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/retries-and-fallbacks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Retries & Fallbacks: How retries and fallbacks work together."
relates_to: ["bifrost-features-retries-and-fallbacks", "bifrost-features-retries-and-fallbacks-5", "bifrost-features-retries-and-fallbacks-7"]
---

# Retries & Fallbacks

> Source: https://docs.getbifrost.ai/features/retries-and-fallbacks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Retries & Fallbacks: How retries and fallbacks work together.

## How retries and fallbacks work together

The two mechanisms form a nested resilience loop. Retries run inside each provider attempt; fallbacks run across providers once retries are exhausted.

```mermaid theme={null}
sequenceDiagram
    participant App
    participant Bifrost
    participant Primary as Primary Provider
    participant FB1 as Fallback 1
    participant FB2 as Fallback 2

    App->>Bifrost: Request (primary + fallbacks)

    rect rgb(220, 235, 250)
        note over Bifrost,Primary: Primary provider attempt (with retries)
        Bifrost->>Primary: Attempt 1
        Primary-->>Bifrost: 401 Unauthorized
        note over Bifrost: Key marked dead, rotate (no backoff)
        Bifrost->>Primary: Attempt 2 (different key)
        Primary-->>Bifrost: 429 Rate Limit
        note over Bifrost: Backoff + rotate key
        Bifrost->>Primary: Attempt 3 (different key)
        Primary-->>Bifrost: 503 Unavailable
        note over Bifrost: Backoff (same key)
        Bifrost->>Primary: Attempt 4
        Primary-->>Bifrost: 503 Unavailable
        note over Bifrost: max_retries exhausted
    end

    rect rgb(235, 250, 220)
        note over Bifrost,FB1: Fallback 1 attempt (with its own retries)
        Bifrost->>FB1: Attempt 1
        FB1-->>Bifrost: 500 Server Error
        note over Bifrost: Backoff
        Bifrost->>FB1: Attempt 2
        FB1-->>Bifrost: ✓ Success
    end

    Bifrost-->>App: Response (from Fallback 1)
```

**Key point:** each provider in the chain - primary and every fallback - gets its own full `max_retries` budget. A primary configured with `max_retries: 3` and two fallbacks each also configured with `max_retries: 3` means up to 12 total attempts before giving up.

<Info>
  The retry budget is set per-provider in `network_config`. If your fallback providers have different retry configurations, each will use their own settings.
</Info>

***

## Auditing retry and fallback decisions

Every retry transition and every fallback transition is recorded on the request's **routing engine log trail** under the engine name `core`. This is the same per-request trail that plugins like `governance`, `loadbalancing`, `routing-rule`, and `model-catalog` write to when they make routing decisions — so the chain reads end-to-end: which engine picked the primary, what the primary failed with, what core retried with, and which fallback ultimately served the response.

Entries core emits:

| Phase | Level | Shape |
| - | - | - |
| Primary failed, entering fallback loop | Info | `Primary <p>/<m> failed (<type> HTTP <code>); evaluating N configured fallback(s)` |
| Each fallback iteration | Info | `Trying fallback i/N: <p>/<m> (previous attempt failed: <type> HTTP <code>)` |
| Fallback skipped (no provider config) | Warn | `Fallback <p>/<m> skipped: missing provider config` |
| Fallback succeeded | Info | `Request served by fallback <p>/<m> (attempt i/N)` |
| Fallback halted by short-circuit | Error | `Fallback <p>/<m> failed (<type> HTTP <code>); halting further fallbacks` |
| All fallbacks exhausted | Error | `All N fallback(s) exhausted; returning primary error (<type> HTTP <code>)` |
| Retry transition (rotated key) | Info | `Retry n/N for <p>/<m> (previous attempt failed: <type> HTTP <code>; rotated key=<name>)` |
| Retry transition (same key) | Info | `Retry n/N for <p>/<m> (previous attempt failed: <type> HTTP <code>; same key=<name>)` |
| Retry transition (keyless provider) | Info | `Retry n/N for <p>/<m> (previous attempt failed: <type> HTTP <code>)` |
| Retries succeeded | Info | `Request to <p>/<m> succeeded after N retry attempt(s)` |
| Retries exhausted | Error | `Retries exhausted for <p>/<m> after N attempt(s); last error: <type> HTTP <code>` |
