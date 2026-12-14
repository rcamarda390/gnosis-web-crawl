---
title: "Routers: Observability"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Observability."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-21.md
  - by-subject/bifrost/features/bifrost-features-routers-23.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Observability.

## Observability

A request a router takes records the router and the tier in its log:

| Field | Values | Meaning |
| - | - | - |
| model_router_id | Router ID | The router that took the request |
| model_router_name | Router name | Its name when the request ran |
| complexity_tier | SIMPLE, MEDIUM, COMPLEX | The tier the request was classified into |
| complexity_mechanism | semantic, decision, llm, session, skipped | How the tier was produced: a phrase match, the decision model, the LLM classifier, a reused session tier, or no tier at all (skipped) |
| complexity_score | Backend-specific number | Similarity of the matched reference phrase. Set only for semantic |

In the log explorer, filter by Routers, tier, and mechanism; a log's detail shows the router that took it. View logs on a router's page and View requests on its Overview open this filter. The logs API takes the same filters:

```bash theme={null}
curl "http://localhost:8080/api/logs?model_router_ids=support&complexity_tiers=COMPLEX"
```

The routing decision log shows each step:

```text theme={null}
Model router 'Support' tier=COMPLEX → provider=anthropic, model=claude-opus-5-5
Model router 'Support' has no model for tier=MEDIUM; keeping provider=openai, model=gpt-4o
Model router 'Support' produced no tier; keeping provider=openai, model=gpt-4o
Decision model complexity: tier=MEDIUM confidence=0.90 model=typesafe/jev-latest
Semantic complexity: tier=MEDIUM similarity=0.62 matched="produce a customer-facing incident summary from an already established cause and remediation."
LLM complexity: tier=COMPLEX model=openai/gpt-4o-mini
```

When no router takes a request, the log says nothing about routers. To find out why, check the router is on, then its scope and condition against the request.

## Observability (cont. 1)

Telemetry. Spans carry bifrost.complexity_tier, bifrost.complexity_mechanism, and bifrost.complexity_score. Semantic embedding cost is in bifrost_routing_embedding_requests_total and bifrost_routing_embedding_cost_total, and LLM classifier cost in bifrost_routing_llm_requests_total and bifrost_routing_llm_cost_total. Decision-model usage goes into the request's routing cost and budgets. See [Telemetry](by-subject/bifrost/features/bifrost-features-telemetry.md) and [Prometheus](by-subject/bifrost/features/bifrost-features-observability-prometheus.md).

Audit log (Enterprise). Router changes are recorded as model_router.created, model_router.updated, model_router.deleted, model_router.reset, model_router.targets_updated, model_router.routing_updated, model_router.phrases_added, and model_router.warmup_retried. See [Audit Logs](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md).

## Access control

> [!NOTE]
>
> Enterprise only.

* RBAC. Routers have their own Routers resource, separate from Governance (which keeps the Complexity Router) and RoutingRules. View reads routers, Create adds, resets, retries warmup, and runs classify, Update edits them, and Delete removes them. See [Role-Based Access Control](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md).
* Data access control. A user sees the routers whose routing falls inside their data scope; any other router reads as not found (404). See [Data Access Control](by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md).

## Moving from the Complexity Router

The Complexity Router, the complexity_tier routing-rule variable, governance.complexity_analyzer_config, the Helm complexityAnalyzerConfig value, and the /api/routing/complexity-analyzer-* endpoints are deprecated and will be replaced by Routers in Bifrost v3.0.0.

Your current setup keeps working, and v3.0.0 will include a migration that moves it to routers, so nothing has to move right away. We still recommend moving existing setups now, and using Routers for new ones, to get what routers add today: a router for each use case, each tier sent to its own model without routing rules, and per-router traffic. The rest of this section shows how to move by hand.
