---
title: "Retries & Fallbacks"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/retries-and-fallbacks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Retries & Fallbacks."
relates_to:
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks-2.md
---

# Retries & Fallbacks

> Source: https://docs.getbifrost.ai/features/retries-and-fallbacks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Retries & Fallbacks.

> Automatic retry with exponential backoff and provider failover. Retries handle transient errors within a provider; fallbacks switch to a different provider when the primary fails.

## Overview

Bifrost provides two complementary layers of resilience:

* Retries - When a provider returns a transient server error (network issue, 5xx) or a per-key failure (a 429 rate limit, a rejected credential, an exhausted quota, a model this key cannot reach, a retired model), Bifrost automatically retries the same request against the same provider. Transient-server retries reuse the same key with exponential backoff; per-key failures rotate to a different API key from your pool. Backoff is skipped only when rotating away from a *permanent* per-key failure where waiting offers nothing; for 429 rotations a backoff is still applied to let account-level quota windows slide.
* Fallbacks - When the primary provider fails, after whatever retries it was given, Bifrost moves on to the next provider in your fallback chain. Each fallback provider gets its own full retry budget.

Together, they let you build LLM-powered applications that stay up through rate limits, transient outages, and even full provider failures - with no changes required in your application code.

## How retries work

When a request fails with a retryable error, Bifrost:

1. Classifies the failure (see how failures are classified) as a per-key failure (the key or the account behind it is the problem), a transient server failure (the upstream is the problem: 5xx / network / DNS), or a request failure (no key would have served it).
2. On per-key failures, rotates to a different API key from the pool (if multiple keys are configured). Two sub-cases:
   * Permanent per-key failure (rejected credential, exhausted quota, model this key cannot reach, retired model, region block): mark the key dead for the remainder of the request and rotate immediately with no backoff, since waiting changes nothing for that key. The failed attempt is not charged against max_retries: the budget bounds retries against a key that might recover, not the walk to the next key, so a pool is walked even at the default max_retries: 0.
   * Rate limit (429): mark the key as used-this-cycle and rotate, but still apply backoff, since providers often enforce account-level quotas shared across keys, so the new key may not have fresh capacity until the window slides.
3. On transient server failures (5xx, DNS, connection refused): reuse the same key and wait using exponential backoff with jitter before the next attempt.

## How retries work (cont. 1)

4. Continues until the request succeeds, max_retries is exhausted, or every key is permanently dead. When any key was refused for the model (no access, no such deployment, retired) or for the request's location, that error is returned whichever key died last: a 404 for a model no key serves stays a 404, and a region block comes back as the provider sent it. Otherwise every key was rejected for an account-level reason (credential, quota), and within the configured budget Bifrost returns 502 upstream_credentials_exhausted rather than the raw 4xx, to make it clear the caller's Bifrost API key is fine and the configured provider credentials are not; when the pool ran out on an attempt granted beyond the budget, the last upstream error is returned as is. A key the caller sent with the request ([x-bf-direct-key](by-subject/bifrost/providers/bifrost-providers-request-options.md)) is the exception: the refusal is about the caller's own key, so the provider's error is returned as sent, whatever max_retries is.
