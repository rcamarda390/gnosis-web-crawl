---
title: "Audit Logs: Providers, models and pricing"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Audit Logs: Providers, models and pricing."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-4.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-6.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Audit Logs: Providers, models and pricing.

## Providers, models and pricing

| Event | What it means and when it occurs |
| - | - |
| provider.created | A model provider is added. |
| provider.updated | A provider's configuration changes, such as network settings or concurrency. |
| provider.deleted | A provider is removed. |
| provider.models_refreshed | The model list for every key of a provider is fetched again from the provider. |
| provider_key.created | An API key is added to a provider. The key value is never stored in the event. |
| provider_key.updated | A provider key's settings change, such as weight, models or the key value itself. |
| provider_key.deleted | A provider key is removed. |
| provider_key.models_refreshed | The model list for one provider key is fetched again. |
| provider_governance.updated | Budgets or rate limits that apply to a whole provider are set or changed. |
| provider_governance.deleted | Provider-level budgets and rate limits are removed. |
| model_config.created | Budgets or rate limits are set for a specific model. |
| model_config.updated | A model's budgets or rate limits change. |
| model_config.deleted | A model's budgets and rate limits are removed. |
| model_catalog.updated | Entries in the model catalog, such as pricing attributes, are edited. |
| pricing_override.created | A custom price is set for a model, overriding the synced pricing data. |
| pricing_override.updated | A custom price changes. |
| pricing_override.deleted | A custom price is removed and the model goes back to synced pricing. |
| pricing.synced | An admin forces an immediate sync of pricing data. |

## Routing

| Event | What it means and when it occurs |
| - | - |
| routing_rule.created | A routing rule is created. |
| routing_rule.updated | A routing rule changes. |
| routing_rule.deleted | A routing rule is deleted. |
| model_router.created | A router is created. |
| model_router.updated | A router's name, description, or classifier settings change. |
| model_router.deleted | A router is deleted, with its models and routing. |
| model_router.reset | A router's reference phrases go back to the built-in defaults. |
| model_router.targets_updated | The models a router sends each tier to change. |
| model_router.routing_updated | A router is turned on or off, or its scope, priority, or condition changes. |
| model_router.phrases_added | Reference phrases are added to a router. |
| model_router.warmup_retried | A failed semantic warmup of a router is started again. |
| complexity_analyzer_config.updated | The deprecated Complexity Router is reconfigured. |
| complexity_analyzer_config.reset | The deprecated Complexity Router goes back to its default reference phrases. |
| complexity_analyzer.warmup_retried | A failed semantic warmup of the deprecated Complexity Router is started again. |
| complexity_generation.deleted | A stored phrase-vector generation that is no longer serving is deleted. |
| adaptive_routing_config.updated | Adaptive load balancing settings change. |
| adaptive_routing.conditions_cleared | The conditions adaptive routing learned are cleared, so it starts fresh. |
| circuit_breaker_policy.created | A circuit breaker policy is created. |
| circuit_breaker_policy.updated | A circuit breaker policy changes. |
| circuit_breaker_policy.deleted | A circuit breaker policy is deleted. |
