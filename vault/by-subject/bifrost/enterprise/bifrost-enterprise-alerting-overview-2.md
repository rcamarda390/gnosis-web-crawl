---
title: "Alerting: CEL variables"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/alerting/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Alerting: CEL variables."
relates_to: ["bifrost-enterprise-alerting-overview", "bifrost-enterprise-alerting-overview-3"]
---

# Alerting

> Source: https://docs.getbifrost.ai/enterprise/alerting/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Alerting: CEL variables.

## CEL variables

Each rule's CEL expression can reference the following variables, which are populated from the current governance snapshot:

| Variable | Type | Meaning |
| - | - | - |
| `budget_usage_percent` | `double` | Percentage of the budget consumed (`budget_spent / budget_limit * 100`). |
| `budget_spent` | `double` | Absolute dollars spent against the budget. |
| `rate_limit_request_usage_percent` | `double` | Percentage of the request rate limit consumed. |
| `request_usage` | `int` | Absolute request count consumed. |
| `rate_limit_token_usage_percent` | `double` | Percentage of the token rate limit consumed. |
| `token_usage` | `int` | Absolute token count consumed. |
| `scope_type` | `string` | The rule's scope type (`virtual_key`, `team`, or `customer`). |
| `scope_id` | `string` | The rule's scope ID. |
| `target_type` | `string` | The target type (`"budget"`) if the rule targets a specific budget; empty string otherwise. |
| `target_id` | `string` | The target budget ID if the rule targets a specific budget; empty string otherwise. |

<Note>
  It's advisable to set `scope_type`, `scope_id`, and `target_type`/`target_id` through the UI's **Scope Type**, **Scope ID**, and **Evaluate On** fields or through `config.json` rather than the condition builder.
</Note>

<Note>
  When a rule does not target a specific budget, the engine evaluates the expression once per budget in the scope. Each evaluation receives the `target_type` and `target_id` for that budget along with its `budget_spent` and `budget_limit`. Rate limit variables (`request_usage`, `token_usage`, and their limits) are populated from the scope's highest-utilization rate limits.
</Note>

## CEL variables (cont. 1)

Commonly used operators include `==`, `!=`, `>`, `<`, `>=`, and `<=`, combinable with `&&` and `||`. The engine places no restriction beyond that on the standard CEL function library — arithmetic, ternary (`?:`), `in`, and string functions like `.contains()`, `.matches()`, and `size()` are all valid as long as the expression evaluates to a boolean. See [Alert Rules](/enterprise/alerting/alert-rules) for CEL expression examples.

***

## Scopes

Every rule must specify a scope type and a scope ID. The following scopes are supported:

| Scope | Description |
| - | - |
| `virtual_key` | A specific virtual key. |
| `team` | A specific team. |
| `customer` | A specific customer. |

A scope ID is required. There are no wildcard or global scopes.

***

## Budget targeting

In addition to the scope, a rule can optionally target a specific governance object. The only supported target type is `"budget"`.

| Behavior | `target_type` | `target_id` |
| - | - | - |
| Evaluate all budgets in scope | Not set (or `null`) | Not set (or `null`) |
| Evaluate a specific budget | `"budget"` | The budget's ID |

When a target is set, only metrics for that specific budget are evaluated. Rate limit variables are still populated from the scope's active rate limits.

***

## Cooldowns

Alerting uses a dual-layer cooldown system to prevent alert storms:

* **Rule cooldown**: Suppresses repeat notifications for the same rule, scope, and target until the cooldown window elapses. Default is 60 seconds. The cooldown window is measured from the latest successful send for that rule and target.
* **Channel cooldown**: An optional per-channel cooldown that suppresses a channel after it receives any alert. Default is 0 seconds (no suppression). Useful when one channel (such as PagerDuty) should be notified less frequently than another (such as Slack) for the same rule.

Cooldowns are enforced from compact state in Bifrost's shared key-value store. Successful deliveries update that state before their [alert history](/enterprise/alerting/alert-history) row is appended. On startup, leadership changes, or relevant rule configuration changes, Bifrost rebuilds the required state with bounded aggregate reads from alert history.

***
