---
title: "Provider Routing: Request Flow"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Routing: Request Flow."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-provider-routing.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-11.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-13.md
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Routing: Request Flow.

## Request Flow

1. Request without Provider Prefix

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -d '{"model": "gpt-4o", "messages": [...]}'
```

2. Model Catalog Lookup

Providers supporting gpt-4o: \[openai, azure, groq]

3. Performance Evaluation

* OpenAI: Score 0.92 (low latency, 99% success rate)
* Azure: Score 0.85 (medium latency, 98% success rate)
* Groq: Score 0.65 (high latency recently)

4. Provider Selection

OpenAI selected (highest performance score; a small exploration share is still kept for the others)

5. Request Transformation

```json theme={null}
{
  "model": "openai/gpt-4o",
  "messages": [...],
  "fallbacks": ["azure/gpt-4o", "groq/gpt-4o"]
}
```

## Key Features

| Feature | Description |
| - | - |
| Automatic Optimization | No manual weight tuning required |
| Real-time Adaptation | Weights recomputed every 5 seconds based on live metrics |
| Circuit Breakers | Failing routes automatically removed from rotation |
| Held Keys | Keys a provider refused are held on every node and checked again by one request |
| Fast Recovery | 90% penalty reduction in 30 seconds after issues resolve |
| Health States | Routes transition between Healthy, Degraded, Failed, and Recovering |
| Smart Exploration | Keeps a small, dedicated share of traffic on recovering routes so they can prove recovery |

## Dashboard Visibility

Monitor load balancing performance in real-time:

The Adaptive Routing dashboard with its figures and the Health over time timeline

The dashboard shows:

* Weight distribution across provider-model-key routes
* Performance metrics (error rates, latency, success rates)
* State transitions (Healthy → Degraded → Failed → Recovering)
* Actual vs expected traffic distribution

> [!NOTE]
>
> Scope & tuning: Adaptive routing scores providers and keys per node, from each node's own traffic. Only [held keys](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md) are shared with every node. Health is recalculated every few seconds, while per-request retries and fallbacks act at once. Both levels can be turned on or off separately, and the scoring ships pre-tuned. See [Adaptive Routing](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview.md) for settings and limits.

## How Governance and Load Balancing Interact

When both methods are available in your Bifrost deployment, they work together in a complementary way across two levels.

> [!WARNING]
>
> Key Insight: Load balancing has two levels:
>
> * Level 1 (Direction/Provider): Always runs. A pre-specified provider keeps the primary slot; with the append-fallbacks-to-pinned toggle on, Level 1 still appends its healthy providers as fallbacks, and it can re-route a pinned provider that is failing for the model when the re-route toggle is on
> * Level 2 (Route/Key): Always runs, even when provider is specified
>
> This means key-level optimization works regardless of how the provider was chosen!
