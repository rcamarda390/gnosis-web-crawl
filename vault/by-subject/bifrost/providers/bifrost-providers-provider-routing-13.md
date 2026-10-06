---
title: "Provider Routing: Scoring"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Routing: Scoring."
relates_to: ["bifrost-providers-provider-routing", "bifrost-providers-provider-routing-12", "bifrost-providers-provider-routing-14"]
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Routing: Scoring.

## Scoring

Every 5 seconds the load balancer recomputes a weight for each route from its recent performance. Three signals drive the score, in priority order:

* **Error rate** — the primary, time-decayed signal
* **Token-aware latency** — secondary; a route is compared both to its peers and to its own recent baseline
* **Utilization** — a minor fair-share nudge that discourages overloading any single key

Which signals apply depends on the route's health: healthy routes are scored mainly on errors and latency, while routes that are actively recovering are scored on latency and recovery progress so they aren't held back by stale error history. Provider-level (Level 1) selection scores on error rate and latency only.

<Tip>
  Lower penalties = higher weights = more traffic. The system self-heals by
  quickly penalizing failing routes but decaying those penalties fast once issues
  resolve, so a recovered route returns to full traffic within seconds.
</Tip>

## Request Flow

<Steps>
  <Step title="Request without Provider Prefix">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -d '{"model": "gpt-4o", "messages": [...]}'
    ```
  </Step>

  <Step title="Model Catalog Lookup">
    Providers supporting `gpt-4o`: \[openai, azure, groq]
  </Step>

  <Step title="Performance Evaluation">
    * OpenAI: Score 0.92 (low latency, 99% success rate)
    * Azure: Score 0.85 (medium latency, 98% success rate)
    * Groq: Score 0.65 (high latency recently)
  </Step>

  <Step title="Provider Selection">
    OpenAI selected (highest performance score; a small exploration share is still kept for the others)
  </Step>

  <Step title="Request Transformation">
    ```json theme={null}
    {
      "model": "openai/gpt-4o",
      "messages": [...],
      "fallbacks": ["azure/gpt-4o", "groq/gpt-4o"]
    }
    ```
  </Step>
</Steps>

## Key Features

| Feature | Description |
| - | - |
| **Automatic Optimization** | No manual weight tuning required |
| **Real-time Adaptation** | Weights recomputed every 5 seconds based on live metrics |
| **Circuit Breakers** | Failing routes automatically removed from rotation |
| **Fast Recovery** | 90% penalty reduction in 30 seconds after issues resolve |
| **Health States** | Routes transition between Healthy, Degraded, Failed, and Recovering |
| **Smart Exploration** | Keeps a small, dedicated share of traffic on recovering routes so they can prove recovery |

## Dashboard Visibility

Monitor load balancing performance in real-time:

<Frame>
  <img src="https://mintlify.s3.us-west-1.amazonaws.com/bifrost/media/ui-load-balancing.png" alt="Adaptive Load Balancing Dashboard" />
</Frame>

The dashboard shows:

* Weight distribution across provider-model-key routes
* Performance metrics (error rates, latency, success rates)
* State transitions (Healthy → Degraded → Failed → Recovering)
* Actual vs expected traffic distribution

<Note>
  **Scope & tuning**: Adaptive load balancing operates **per node** (each node routes on its own observed metrics; only rate-limit/TPM backoffs are shared across nodes, and only within a region) and adapts on a **\~5-second cycle** — distinct from per-request fallback, which is immediate. Both levels can be toggled independently, and the scoring parameters ship pre-tuned. See [Adaptive Load Balancing](/enterprise/adaptive-load-balancing) for configuration and limitations.
</Note>

***

## How Governance and Load Balancing Interact

When both methods are available in your Bifrost deployment, they work together in a complementary way across two levels.

<Warning>
  **Key Insight**: Load balancing has **two levels**:

  * **Level 1 (Direction/Provider)**: Always runs. A pre-specified provider keeps the primary slot; with the append-fallbacks-to-pinned toggle on, Level 1 still appends its healthy providers as fallbacks — and it can re-route a circuit-broken pinned provider when that toggle is on
  * **Level 2 (Route/Key)**: **Always runs**, even when provider is specified

  This means key-level optimization works regardless of how the provider was chosen!
</Warning>
