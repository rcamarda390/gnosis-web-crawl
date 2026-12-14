---
title: "Provider Routing: Level 1: Direction (Provider Selection) (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Routing: Level 1: Direction (Provider Selection) (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-provider-routing.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-10.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-12.md
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Routing: Level 1: Direction (Provider Selection) (cont. 1).

## Level 1: Direction (Provider Selection) (cont. 1)

1. Model catalog lookup: Find all configured providers that support the requested model
2. Provider filtering: Filter based on:
   * Allowed models from keys configuration
   * Keys availability for the provider
3. Performance scoring: Score each provider on its recent, realized performance for the model:
   * Error rate — the primary, time-decayed signal
   * Token-aware latency — secondary, comparing the provider both to its peers for the model and to its own recent baseline
4. Smooth selection: Concentrate traffic on the best-scoring providers while keeping a small exploration share for the rest, so a recovered provider keeps getting re-probed. A provider counts as failed for a model only when every configured key that can serve the model is failed; a key that has not been tried yet keeps it in rotation
5. Checking a held provider: When the provider refused every key and one of them is due a check, one request is sent to that provider first with the healthy providers behind it as fallbacks (see [Held keys](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md))
6. Fallbacks created: Remaining healthy providers sorted by performance score (descending) are appended as fallbacks after any the request already carries, deduplicated. With the prune toggle on, configured fallbacks that are failing for the model are removed first and never re-added

## Level 2: Route (Key Selection)

When it runs: Always, even when provider is already specified (by governance, user, or Level 1)

How it works:

1. Get available keys: Fetch all keys for the selected provider
2. Filter by configuration: Apply model restrictions from key configuration
3. Performance scoring: Calculate score for each key based on:
   * Error rates (recent failures)
   * Latency (response time)
   * TPM hits (rate limit violations)
   * Current state (Healthy, Degraded, Failed, Recovering)
4. Smooth weighted selection: Concentrate traffic on higher-weight keys, with a small dedicated probe budget reserved for recovering keys so they can prove recovery
5. Failed keys: A key that is failing for the model gets no traffic until it moves to Recovering
6. Held keys: Skip keys the provider refused (rejected credential, exhausted quota, no model access, retired model, blocked region, rate limit) until their wait is over, then let one request through to check each. When every key is held the request is sent anyway. See [Held keys](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md)

## Scoring

Every 5 seconds the load balancer recomputes a weight for each route from its recent performance. Three signals drive the score, in priority order:

* Error rate — the primary, time-decayed signal
* Token-aware latency — secondary; a route is compared both to its peers and to its own recent baseline
* Utilization — a minor fair-share nudge that discourages overloading any single key

Which signals apply depends on the route's health: healthy routes are scored mainly on errors and latency, while routes that are actively recovering are scored on latency and recovery progress so they aren't held back by stale error history. Provider-level (Level 1) selection scores on error rate and latency only.

> [!TIP]
>
> Lower penalties = higher weights = more traffic. The system self-heals by
> quickly penalizing failing routes but decaying those penalties fast once issues
> resolve, so a recovered route returns to full traffic within seconds.
