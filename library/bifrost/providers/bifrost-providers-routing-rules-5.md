---
title: "Routing Rules: Configuration (cont. 3)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routing Rules: Configuration (cont. 3)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-routing-rules.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-4.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-6.md
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routing Rules: Configuration (cont. 3).

## Configuration (cont. 3)

> [tab] config.json
>
> Define routing rules in your config.json file under the governance configuration:
>
> Structure:
>
> ```json theme={null}
> {
>   "governance": {
>     "routing_rules": [
>       {
>         "id": "rule-uuid-123",
>         "name": "Premium Tier Route",
>         "description": "Route premium users to fast provider",
>         "enabled": true,
>         "cel_expression": "headers[\"x-tier\"] == \"premium\"",
>         "targets": [
>           { "provider": "openai", "model": "gpt-4o", "weight": 0.7 },
>           { "provider": "azure",  "model": "gpt-4o", "weight": 0.3 }
>         ],
>         "fallbacks": ["groq/gpt-3.5-turbo"],
>         "scope": "global",
>         "scope_id": null,
>         "priority": 10
>       },
>       {
>         "id": "rule-uuid-456",
>         "name": "Budget Overflow Route",
>         "description": "Route to cheaper provider when budget is high",
>         "enabled": true,
>         "cel_expression": "budget_used > 85",
>         "targets": [
>           { "provider": "groq", "model": "llama-2-70b", "weight": 1 }
>         ],
>         "fallbacks": [],
>         "scope": "team",
>         "scope_id": "team-ml-ops",
>         "priority": 5
>       }
>     ]
>   }
> }
> ```
>
> Fields:
>
> * id (string, auto-generated): Unique rule identifier (UUID)
> * name (string, required): Rule name (must be unique within scope)
> * description (string, optional): Internal documentation
> * enabled (boolean): Whether rule is active
> * chain\_rule (boolean, default: false): When true, re-evaluates the full routing chain after this rule matches, using the resolved provider/model as the new context. See Rule Chaining.
> * cel\_expression (string): CEL expression for rule matching
> * targets (array, required): One or more routing targets. Each target has:
>   * provider (string, optional): Target provider - omit to use the incoming request provider

## Configuration (cont. 4)

>   * model (string, optional): Target model - omit to use the incoming request model
>   * key_id (string, optional): UUID of the API key to pin - requires provider to be present; omit for load-balanced key selection
>   * weight (number, required): Probability weight - all weights in a rule must sum to 1 (e.g. 0.7 + 0.3 = 1.0)
> * fallbacks (array\[string]): Fallback providers in "provider/model" format
> * scope (string): Scope level - "global", "customer", "team", or "virtual\_key"
> * scope\_id (string, optional): ID of scoped entity (null for global scope)
> * priority (number): Rule evaluation order within scope (lower = evaluated first). Each priority can be used once per scope (scope plus scope_id); a duplicate is rejected with 409 Conflict
>
> Loading from config.json:
> Routes are automatically loaded on startup from the config.json governance section. Changes require application restart.
>
> id is optional in config.json. A rule with an id is matched to the stored rule by id; a rule without one is matched by name, scope and scope_id, and gets a generated ID the first time it is stored. See [Matching rules across restarts](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance.md).
>
> Example with Multiple Rules:
>
> ```json theme={null}
> {
>   "governance": {
>     "routing_rules": [
>       {
>         "id": "tier-based",
>         "name": "Premium Tier Fast Track",
>         "enabled": true,
>         "cel_expression": "headers[\"x-tier\"] == \"premium\"",
>         "targets": [
>           { "provider": "openai", "model": "gpt-4o", "weight": 1 }
>         ],
>         "fallbacks": ["azure/gpt-4o"],
>         "scope": "global",
>         "priority": 0
>       },
>       {
>         "id": "capacity-failover",
>         "name": "Budget Exhaustion Fallback",
>         "enabled": true,
>         "cel_expression": "budget_used > 90",
>         "targets": [
