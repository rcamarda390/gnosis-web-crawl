---
title: "Routing Rules: Configuration (cont. 4)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Routing Rules: Configuration (cont. 4)."
relates_to: ["bifrost-providers-routing-rules", "bifrost-providers-routing-rules-5", "bifrost-providers-routing-rules-7"]
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Routing Rules: Configuration (cont. 4).

## Configuration (cont. 4)

    * **id** (string, auto-generated): Unique rule identifier (UUID)
    * **name** (string, required): Rule name (must be unique within scope)
    * **description** (string, optional): Internal documentation
    * **enabled** (boolean): Whether rule is active
    * **chain\_rule** (boolean, default: `false`): When `true`, re-evaluates the full routing chain after this rule matches, using the resolved provider/model as the new context. See [Rule Chaining](#rule-chaining).
    * **cel\_expression** (string): CEL expression for rule matching
    * **targets** (array, required): One or more routing targets. Each target has:
      * `provider` (string, optional): Target provider - omit to use the incoming request provider
      * `model` (string, optional): Target model - omit to use the incoming request model
      * `key_id` (string, optional): UUID of the API key to pin - requires `provider` to be present; omit for load-balanced key selection
      * `weight` (number, required): Probability weight - all weights in a rule must sum to 1 (e.g. 0.7 + 0.3 = 1.0)
    * **fallbacks** (array, optional): Ordered fallback chain, tried after every target fails. Each entry is either the string `"provider/model"` (use `"provider/"` to keep the incoming model), or an object:
      * `provider` (string, required): Fallback provider
      * `model` (string, optional): Fallback model - omit to use the incoming request model
      * `key_id` (string, optional): UUID of the API key to pin - omit for load-balanced key selection. In `config.json` use `provider_key_name` instead, which resolves to a key ID at load time. A fallback whose pinned key is missing from that provider's pool is skipped, and the chain moves on
    * **scope** (string): Scope level - "global", "customer", "team", or "virtual\_key"
    * **scope\_id** (string, optional): ID of scoped entity (null for global scope)
    * **priority** (number): Rule evaluation order within scope (lower = evaluated first)

## Configuration (cont. 5)

    **Loading from config.json:**
    Routes are automatically loaded on startup from the `config.json` governance section. Changes require application restart.

    **Example with Multiple Rules:**

    ```json theme={null}
    {
      "governance": {
        "routing_rules": [
          {
            "id": "tier-based",
            "name": "Premium Tier Fast Track",
            "enabled": true,
            "cel_expression": "headers[\"x-tier\"] == \"premium\"",
            "targets": [
              { "provider": "openai", "model": "gpt-4o", "weight": 1 }
            ],
            "fallbacks": ["azure/gpt-4o"],
            "scope": "global",
            "priority": 0
          },
          {
            "id": "capacity-failover",
            "name": "Budget Exhaustion Fallback",
            "enabled": true,
            "cel_expression": "budget_used > 90",
            "targets": [
              { "provider": "groq", "model": "llama-2-70b", "weight": 1 }
            ],
            "fallbacks": [],
            "scope": "global",
            "priority": 5
          },
          {
            "id": "team-preference",
            "name": "ML Team Anthropic Route",
            "enabled": true,
            "cel_expression": "team_name == \"ml-research\"",
            "targets": [
              { "provider": "anthropic", "model": "claude-3-opus-20240229", "weight": 1 }
            ],
            "fallbacks": ["bedrock/claude-3-opus"],
            "scope": "team",
            "scope_id": "team-ml-research",
            "priority": 0
          }
        ]
      }
    }
    ```
  </Tab>
</Tabs>

***

## Real-World Use Cases

**When to use Routing Rules:**

* Dynamic routing based on request headers or parameters
* Capacity-based routing (route to fallback when budget/rate limit is high)
* Organization-based routing (different rules for different teams/customers)
* A/B testing or canary deployments
* Conditional provider override based on complex logic
