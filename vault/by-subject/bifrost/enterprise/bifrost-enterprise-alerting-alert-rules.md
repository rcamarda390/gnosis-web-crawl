---
title: "Alert Rules"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/alerting/alert-rules.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Alert Rules."
relates_to: ["bifrost-enterprise-alerting-alert-rules-2"]
---

# Alert Rules

> Source: https://docs.getbifrost.ai/enterprise/alerting/alert-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Alert Rules.

> Define CEL-based alert rules in Bifrost Enterprise - scope them to virtual keys, teams, or customers, optionally target a specific budget, and send triggers to channels.

## Overview

An **alert rule** defines a CEL expression over governance metrics and the channels to notify when that expression evaluates to `true`. Rules are scoped to a governance entity (virtual key, team, or customer) and can optionally target a specific budget.

## Anatomy of a rule

| Field | Type | Description |
| - | - | - |
| `name` | string | Human-readable rule name. |
| `scope_type` | string | One of `virtual_key`, `team`, `customer`. |
| `scope_id` | string | The ID of the scoped entity. Required. |
| `cel_expression` | string | The CEL expression evaluated against governance metrics. Must evaluate to a boolean. |
| `channel_ids` | array | One or more [channel](/enterprise/alerting/alert-channels) IDs to notify. |
| `target_type` | string | Optional. Set to `"budget"` to target a specific budget. |
| `target_id` | string | The ID of the target budget. Only valid when `target_type` is `"budget"`. |
| `description` | string | Optional description of the rule. |
| `enabled` | boolean | Whether the rule is active. Default `true`. |
| `cooldown_milliseconds` | integer | Minimum milliseconds between notifications for the same rule, scope, and target. Must be a multiple of 1000 (whole seconds). API only; `config.json` uses `cooldown_seconds`. |

***

## CEL expressions

Rules use [CEL](https://github.com/google/cel-spec) expressions evaluated against the [CEL variables](/enterprise/alerting/overview#cel-variables) populated from governance snapshots. Commonly used operators include `==`, `!=`, `>`, `<`, `>=`, and `<=`, combined using `&&` (and) and `||` (or). The engine accepts any expression from the standard CEL function library as long as it evaluates to a boolean, including arithmetic, ternary (`?:`), `in`, and string functions like `.contains()`.

<Note>
  The [Web UI](#creating-a-rule) condition builder only exposes six fields — `budget_usage_percent`, `budget_spent`, `rate_limit_request_usage_percent`, `rate_limit_token_usage_percent`, `request_usage`, and `token_usage` — with a fixed set of comparison operators. For the `budget_limit`/`request_limit`/`token_limit` variables, `scope_type`/`scope_id`/`target_type`/`target_id`, or any expression the builder doesn't support, write the `cel_expression` directly via the [API](#creating-a-rule) or [config.json](#configjson).
</Note>

## Budget examples

```python theme={null}
# Alert when any budget in the scope reaches 80% or more
budget_usage_percent >= 80.0
```

```python theme={null}
# Alert when absolute spend crosses a threshold
budget_spent > 1000.0
```

```python theme={null}
# Alert when a specific budget exceeds 50% AND spending is above $100
budget_usage_percent > 50.0 && budget_spent > 100.0
```

## Rate limit examples

```python theme={null}
# Alert when request rate limit usage reaches 80%
rate_limit_request_usage_percent >= 80.0
```

```python theme={null}
# Alert when either request or token rate limit usage is above 90%
rate_limit_request_usage_percent >= 90.0 || rate_limit_token_usage_percent >= 90.0
```

```python theme={null}
# Alert on absolute request count
request_usage > 10000
```

## Compound examples

```python theme={null}
# Alert on high budget usage AND high request volume
budget_usage_percent > 80.0 && request_usage > 10000
```

```python theme={null}
# Alert on budget exhaustion OR rate limit exhaustion
budget_usage_percent >= 100.0 || rate_limit_token_usage_percent >= 100.0
```

***

## Scopes

Rules must specify a scope type and a scope ID. The following scopes are supported:

| Scope | Description |
| - | - |
| `virtual_key` | A virtual key. |
| `team` | A team. |
| `customer` | A customer. |

The scope ID must be non-empty and identify an existing governance entity. The API validates that the referenced entity exists before creating or updating a rule.

***
