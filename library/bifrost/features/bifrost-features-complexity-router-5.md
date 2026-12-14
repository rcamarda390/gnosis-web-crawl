---
title: "Complexity Router: Routing with complexity_tier"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/complexity-router.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Complexity Router: Routing with complexity_tier."
relates_to:
  - by-subject/bifrost/features/bifrost-features-complexity-router.md
  - by-subject/bifrost/features/bifrost-features-complexity-router-4.md
  - by-subject/bifrost/features/bifrost-features-complexity-router-6.md
---

# Complexity Router

> Source: https://docs.getbifrost.ai/features/complexity-router.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Complexity Router: Routing with complexity_tier.

## Routing with complexity_tier

Once a classifier is ready, use complexity_tier in any CEL routing rule, on its own or combined with headers, request type, scope, or any other condition.

> [!NOTE]
>
> Complexity Router only sets complexity_tier; it does not create rules. Add a rule for each tier you want to route. A [router](by-subject/bifrost/features/bifrost-features-routers.md) does both in one place.

### Available operators

| Operator | CEL syntax | Example |
| - | - | - |
| Equal | == | complexity_tier == "COMPLEX" |
| Not equal | != | complexity_tier != "SIMPLE" |
| In list | in | complexity_tier in ["MEDIUM", "COMPLEX"] |
| Not in list | !(x in [...]) | !(complexity_tier in ["SIMPLE", "MEDIUM"]) |

### Combining with other rule conditions

For example:

```cel theme={null}
headers["x-tier"] == "premium" && complexity_tier == "COMPLEX"
headers["x-region"] == "us-east" && complexity_tier in ["MEDIUM", "COMPLEX"]
request_type == "chat_completion" && complexity_tier != "SIMPLE"
team_name == "ml-research" && headers["x-env"] == "prod" && complexity_tier == "COMPLEX"
```

### Use case examples

#### Complex carve-out

Route only frontier-worthy requests to your strongest model and let everything else keep using your existing routing:

```json theme={null}
{
  "id": "complexity-complex",
  "name": "Complex → Frontier model",
  "enabled": true,
  "cel_expression": "complexity_tier == \"COMPLEX\"",
  "targets": [{ "provider": "anthropic", "model": "claude-opus-4-5", "weight": 1 }],
  "scope": "global",
  "priority": 0
}
```

#### Full three-tier ladder

See [Example: a three-tier ladder](by-subject/bifrost/features/bifrost-features-routers.md) for the three rules and the single router that replaces them.

## Observability

When a routing rule references complexity_tier, the request log records complexity_tier, complexity_mechanism (semantic, decision, llm, session, or skipped), and complexity_score (Semantic only). Filter the log explorer by tier and mechanism, or call the logs API:

```bash theme={null}
curl "http://localhost:8080/api/logs?complexity_tiers=COMPLEX&complexity_mechanisms=semantic"
```

Requests that never touched a complexity rule carry no complexity fields. complexity_score is shown but not filterable, and old REASONING rows are still filterable. The routing decision log lines, spans, and Prometheus metrics are the same as for routers; see [Observability](by-subject/bifrost/features/bifrost-features-routers.md).

## Troubleshooting

### Rule not matching when complexity\_tier is set

First check that the classifier publishes a tier: classification runs only when a routing rule references complexity_tier, and the request needs user text (a system prompt alone is not enough). When classification is unavailable (unsupported input, provider failure, timeout, or a semantic match below min_similarity), the rule does not match and evaluation moves to the next rule, unless session state supplies a tier.

For classifier problems (everything skipped, wrong tiers, fallbacks not running), see [Troubleshooting](by-subject/bifrost/features/bifrost-features-routers.md) on the Routers page. The checks are the same, using GET /api/routing/complexity-analyzer-status for the status.

### Latency doubled after adding a router

A request that matches a complexity_tier rule and is then taken by a router is classified twice. Move the rule into the router and turn the rule off. See [Moving from the Complexity Router](by-subject/bifrost/features/bifrost-features-routers.md).
