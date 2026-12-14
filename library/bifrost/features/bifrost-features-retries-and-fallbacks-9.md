---
title: "Retries & Fallbacks: Auditing retry and fallback decisions"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/retries-and-fallbacks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Retries & Fallbacks: Auditing retry and fallback decisions."
relates_to:
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks.md
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks-8.md
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks-10.md
---

# Retries & Fallbacks

> Source: https://docs.getbifrost.ai/features/retries-and-fallbacks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Retries & Fallbacks: Auditing retry and fallback decisions.

## Auditing retry and fallback decisions

Every retry transition and every fallback transition is recorded on the request's routing engine log trail under the engine name core. This is the same per-request trail that plugins like governance, loadbalancing, routing-rule, and model-catalog write to when they make routing decisions — so the chain reads end-to-end: which engine picked the primary, what the primary failed with, what core retried with, and which fallback ultimately served the response.

Entries core emits:

| Phase | Level | Shape |
| - | - | - |
| Primary failed, entering fallback loop | Info | Primary <p>/<m> failed (<type> HTTP <code>); evaluating N configured fallback(s) |
| Each fallback iteration | Info | Trying fallback i/N: <p>/<m> (previous attempt failed: <type> HTTP <code>) |
| Fallback skipped (no provider config) | Warn | Fallback <p>/<m> skipped: missing provider config |
| Fallback succeeded | Info | Request served by fallback <p>/<m> (attempt i/N) |
| Fallback halted by short-circuit | Error | Fallback <p>/<m> failed (<type> HTTP <code>); halting further fallbacks |
| All fallbacks exhausted | Error | All N fallback(s) exhausted; returning primary error (<type> HTTP <code>) |
| Retry transition (rotated key) | Info | Retry n/N for <p>/<m> (previous attempt failed: <type> HTTP <code>; rotated key=<name>) |
| Retry transition (same key) | Info | Retry n/N for <p>/<m> (previous attempt failed: <type> HTTP <code>; same key=<name>) |
| Retry transition (keyless provider) | Info | Retry n/N for <p>/<m> (previous attempt failed: <type> HTTP <code>) |
| Retries succeeded | Info | Request to <p>/<m> succeeded after N retry attempt(s) |
| Retries exhausted | Error | Retries exhausted for <p>/<m> after N attempt(s); last error: <type> HTTP <code> |

## Auditing retry and fallback decisions (cont. 1)

The failure context attached to each entry is intentionally categorical — only the error type (e.g. rate_limit_error) and HTTP status code. The upstream provider message is *never* included, since providers can echo back API keys, tokens, or user input. The key identifier surfaced in retry rotation notes is the user-set key name, not the secret value.

When core emits at least one entry on a request, it also adds itself to the request log's routing_engines_used field (deduped — core appears at most once per request even if both the retry and fallback orchestrators were involved).

## Real-world scenarios

Scenario 1: Rate limiting with key rotation

OpenAI key 1 hits its rate limit. Bifrost rotates to key 2 on the next retry - no fallback needed, the request succeeds within the same provider.

Scenario 2: Provider outage

OpenAI is experiencing downtime (returning 503). Bifrost retries with the same key (transient server issue), exhausts max_retries, then fails over to Anthropic. Anthropic succeeds on the first attempt.

Scenario 3: Cascading failure

Both primary and first fallback are down. Bifrost works through each provider's retry budget sequentially until the second fallback succeeds.

Scenario 4: Cost-sensitive fallback

Primary: a premium model for quality. Fallback: a cost-effective alternative. Governance rules can trigger a budget-exceeded error on the primary, which cascades into the fallback chain.

Scenario 5: Revoked credential

OpenAI key 1 was rotated out-of-band and now returns 401. Bifrost marks key 1 permanently dead for this request and immediately rotates to key 2 (no backoff, and no max_retries needed), which succeeds. Future requests will retry key 1 again: the dead-key set is per-request, not persistent. In Bifrost Enterprise, [Adaptive Routing](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md) remembers the refusal instead: key 1 is held out of rotation on every node, and one request checks it again after a wait. If every configured key was revoked and the retry budget outlasted the pool, Bifrost would return 502 upstream_credentials_exhausted instead of bubbling up the raw 401 (which would falsely suggest the *caller's* Bifrost API key is the problem).

Scenario 6: Deployment missing on one key
