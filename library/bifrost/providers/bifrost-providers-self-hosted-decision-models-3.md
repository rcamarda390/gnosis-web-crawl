---
title: "Self-Hosted Decision Models: Pricing"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/self-hosted-decision-models.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Self-Hosted Decision Models: Pricing."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-self-hosted-decision-models.md
  - by-subject/bifrost/providers/bifrost-providers-self-hosted-decision-models-2.md
---

# Self-Hosted Decision Models

> Source: https://docs.getbifrost.ai/providers/self-hosted-decision-models.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Self-Hosted Decision Models: Pricing.

## Pricing

A custom provider has no price in Bifrost's model catalog, so its decisions cost $0 until you add a [pricing override](by-subject/bifrost/providers/bifrost-providers-custom-pricing.md):

* Scope: the provider (optionally one key)
* Match: Exact on a model name such as english, or Wildcard for several
* Request types: decisions
* Rates: input_cost_per_token_decisions and output_cost_per_token_decisions, in USD per token. For \$0.50 per million input tokens, set 0.0000005.

Laya reports 0 output tokens, so only its input rate is charged. Nimble reports one output token per question plus one.

```json theme={null}
{
  "governance": {
    "pricing_overrides": [
      {
        "id": "8a1f6c2e-3b7d-4e59-9c1a-2f4d6e8b0a13",
        "name": "Laya english",
        "scope_kind": "provider",
        "provider_id": "laya",
        "match_type": "exact",
        "pattern": "english",
        "request_types": ["decisions"],
        "pricing_patch": "{\"input_cost_per_token_decisions\":0.0000005}"
      }
    ]
  }
}
```

## Using them in Routers

Pick the custom provider as the decision model on a [router's](by-subject/bifrost/features/bifrost-features-routers.md) Configuration tab (or on the deprecated Complexity Router). Nimble's models come from its listing. For Laya, which lists none, the UI offers the known checkpoints, starting on english when the provider is named after Laya.

* Keep guidance short on Laya. All tier guidance is sent on every request, and english reads only 512 tokens. multilingual reads 1,024.
* Confidence floor. A router's decision.min_confidence is checked by Bifrost against the answer's confidence, or against one derived from its probabilities when that is missing. It is separate from Laya's own min_confidence request field, which the router does not send.
* Keep the model loaded. A request that waits for a model to load goes unclassified once it passes decision.timeout (1.5s by default). For Laya, keep LAYA_PRELOAD=1 with every checkpoint you use, or raise LAYA_MAX_LOADED. For Nimble on Modal, keep the deployment warm, since waking takes minutes.

## Troubleshooting

| Symptom | Cause | Fix |
| - | - | - |
| Laya shows list_models_failed, and the router says it is failing its checks | List Models is on | Turn List Models off |
| Unrelated requests (chat, embeddings) go to Laya | The key allows every model | List the checkpoints in Allowed Models |
| 401 from Laya | LAYA_API_KEY is set but the provider is keyless, or the key differs | Add a key with the same value |
| 422 from Laya | The model name contains a slash | Use a checkpoint name, or a name like auto |
| min_confidence has no effect | Extra params are not passed through | Add x-bf-passthrough-extra-params: true |
| 503 from Nimble | The deployment is waking from idle | Wait and retry |
| Cost is $0 | No pricing override | Add a decisions override |

## Next Steps

* [Decisions](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md) - Request and response format
* [TypeSafe](by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md) - How System One requests are converted
* [Routers](by-subject/bifrost/features/bifrost-features-routers.md) - Route requests by complexity with a decision model
* [Custom Pricing](by-subject/bifrost/providers/bifrost-providers-custom-pricing.md) - Price self-hosted models
