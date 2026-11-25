---
title: "Alerting: Rules"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/alerting.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Alerting: Rules."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-alerting.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-alerting-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-alerting-4.md
---

# Alerting

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/alerting.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Alerting: Rules.

## Rules

Rules evaluate CEL expressions against governance metrics collected for a virtual key, team, or customer.

| Field | Required | Description |
| - | - | - |
| id | Yes | Stable rule ID. |
| name | Yes | Operator-facing rule name. |
| description | No | Optional description. |
| enabled | Yes | Whether this rule is evaluated. |
| scope_type | Yes | virtual_key, team, or customer. |
| scope_id | Yes | ID of the scoped virtual key, team, or customer. |
| cel_expression | Yes | CEL expression that evaluates to a boolean. |
| query | No | Optional UI query-builder representation of cel_expression. |
| cooldown_seconds | No | Minimum seconds between notifications for this rule. Default is 60. Set 0 to disable rule-level cooldown. |
| notify_once_per_reset_cycle | No | When true, notify at most once per matched budget or rate-limit reset cycle. |
| channel_ids | Yes | One or more alert channel IDs. |
| target_type | Conditional | Use budget with target_id to evaluate one specific budget. |
| target_id | Conditional | Required when target_type is set. |

### Scopes and targets

Every rule must have a scope. A rule can either evaluate all budgets for that scope or target one budget explicitly.

| Behavior | target_type | target_id |
| - | - | - |
| Evaluate all budgets in the scope | Omit | Omit |
| Evaluate one budget | budget | Budget ID |

target_type and target_id must be provided together.

### CEL examples

```python theme={null}
# Any budget in the scope reaches 80%
budget_usage_percent >= 80.0
```

```python theme={null}
# Absolute spend crosses $100
budget_spent > 100.0
```

```python theme={null}
# Request rate limit reaches 90%
rate_limit_request_usage_percent >= 90.0
```

```python theme={null}
# Either budget or token rate limit is exhausted
budget_usage_percent >= 100.0 || rate_limit_token_usage_percent >= 100.0
```

For the complete variable list, see [Alerting CEL variables](by-subject/bifrost/enterprise/bifrost-enterprise-alerting-overview.md).

## Specific budget example

Use target_type: "budget" and target_id when a rule should evaluate one budget instead of every budget in the scope.

```json theme={null}
{
  "alerting": {
    "rules": [
      {
        "id": "vk-platform-monthly-budget-90",
        "name": "Platform monthly budget at 90%",
        "enabled": true,
        "scope_type": "virtual_key",
        "scope_id": "vk-platform",
        "target_type": "budget",
        "target_id": "budget-platform-monthly",
        "cel_expression": "budget_usage_percent >= 90.0",
        "channel_ids": ["pagerduty-prod"],
        "cooldown_seconds": 600
      }
    ]
  }
}
```

## Reset-cycle notifications

Set notify_once_per_reset_cycle when you want one notification per budget or rate-limit reset window, instead of repeated sends based on a cooldown.

```json theme={null}
{
  "alerting": {
    "rules": [
      {
        "id": "team-token-limit-cycle",
        "name": "Team token limit per reset cycle",
        "enabled": true,
        "scope_type": "team",
        "scope_id": "team-platform",
        "cel_expression": "rate_limit_token_usage_percent >= 90.0",
        "channel_ids": ["slack-platform"],
        "notify_once_per_reset_cycle": true
      }
    ]
  }
}
```

This is useful for rate limits and recurring budgets because the same condition can remain true until the reset window rolls over.

## Clusters

In a Bifrost Enterprise cluster, only the leader evaluates alert rules and writes alert history. Followers can serve inference traffic and update shared governance usage, but they do not dispatch duplicate alerts.

No extra alerting configuration is required for cluster mode. Configure clustering separately under [cluster_config](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-cluster.md).

## Validation

Add the schema URL to get editor autocomplete and validation:

```json theme={null}
{
  "$schema": "https://www.getbifrost.ai/schema"
}
```

The schema validates the channel type, required channel config, rule scopes, required channel_ids, and the target_type / target_id pairing.
