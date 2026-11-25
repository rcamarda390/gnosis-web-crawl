---
title: "Alert Rules: Budget targeting"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/alerting/alert-rules.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Alert Rules: Budget targeting."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-alerting-alert-rules.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-alerting-alert-rules-3.md
---

# Alert Rules

> Source: https://docs.getbifrost.ai/enterprise/alerting/alert-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Alert Rules: Budget targeting.

## Budget targeting

By default, a rule evaluates its CEL expression against every budget belonging to its scope. You can narrow evaluation to a specific budget by setting target_type to "budget" and target_id to the ID of the budget.

| Behavior | target_type | target_id |
| - | - | - |
| Evaluate all budgets in scope | Not set (or null) | Not set (or null) |
| Evaluate a specific budget | "budget" | The budget's ID |

When a target is set, only metrics for that specific budget are used. The budget usage percentage, absolute spend, and limit reflect that budget alone. Rate limit variables are still populated from the scope's active rate limits.

## Cooldowns

The cooldown prevents alert storms by suppressing repeat notifications after a rule fires. The cooldown window is measured from the latest successful send for the same rule, scope, and target. Live checks use Bifrost's shared key-value store; alert history is the durable source used to rebuild that state after startup or leadership changes.

* Default cooldown is 60 seconds. Set to 0 to disable suppression (every match produces a notification).
* The API accepts cooldown_milliseconds, which must be a whole-second value (multiple of 1000).
* config.json accepts cooldown_seconds, which is an integer in seconds.

Channels can add their own [per-channel cooldown](by-subject/bifrost/enterprise/bifrost-enterprise-alerting-alert-channels.md) on top of the rule cooldown.

## Creating a rule

> [tab] Web UI
>
> Open Alerting in the Bifrost dashboard, go to the Rules tab, and click Add Rule.
>
> Alert Rules list showing rule name, scope, and condition columns
>
> 1. Enter a Rule Name and optional Description.
> 2. Choose a Scope Type and select the Scope entity (Virtual Key, Team, or Customer).
> 3. Set Evaluate On to Any Budget, or choose a specific budget to target it directly.
> 4. Select one or more Channels to notify.
>
> Create Alert Rule dialog showing name, scope type, evaluate on, and channel fields
>
> 5. Build the Condition with the rule builder - add individual conditions or nested rule groups, and combine them with AND / OR. The field dropdown offers six metrics: Budget Used %, Budget Spent (\$), Request Limit Used %, Token Limit Used %, Request Usage, and Token Usage. For absolute limits (budget_limit, request_limit, token_limit) or other CEL expressions the builder doesn't expose, use the API or config.json tab instead.
>
> Alert rule condition builder with AND/OR operators and Add Rule / Add Rule Group controls
>
> 6. Optionally set a Cooldown.
> 7. Click Create Rule.

## Creating a rule (cont. 1)

> [tab] API
>
> All endpoints are under /api/alerting/.
>
> | Method | Endpoint | Description |
> | - | - | - |
> | GET | /rules | List all rules. |
> | GET | /rules/{id} | Get a rule by ID. |
> | POST | /rules | Create a rule. |
> | PUT | /rules/{id} | Update a rule. |
> | DELETE | /rules/{id} | Delete a rule. |
>
> Creating a rule validates that the name is set, the scope type is valid, the scope ID is non-empty, the referenced scope entity exists, the CEL expression compiles to a boolean, and at least one channel is attached.
>
> ```bash theme={null}
> curl -X POST https://your-bifrost-gateway/api/alerting/rules \
>   -H "Authorization: Bearer $API_KEY" \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "Budget at 80%",
>     "scope_type": "virtual_key",
>     "scope_id": "vk-123",
>     "cel_expression": "budget_usage_percent >= 80.0",
>     "channel_ids": ["slack-prod"],
>     "cooldown_milliseconds": 300000
>   }'
> ```
>
> To target a specific budget:
>
> ```bash theme={null}
> curl -X POST https://your-bifrost-gateway/api/alerting/rules \
>   -H "Authorization: Bearer $API_KEY" \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "Budget A at 90%",
>     "scope_type": "virtual_key",
>     "scope_id": "vk-123",
>     "target_type": "budget",
>     "target_id": "budget-a",
>     "cel_expression": "budget_usage_percent >= 90.0",
>     "channel_ids": ["slack-prod"],
>     "cooldown_milliseconds": 300000
>   }'
> ```
