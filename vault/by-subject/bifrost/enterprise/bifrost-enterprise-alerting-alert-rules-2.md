---
title: "Alert Rules: Budget targeting"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/alerting/alert-rules.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Alert Rules: Budget targeting."
relates_to: ["bifrost-enterprise-alerting-alert-rules", "bifrost-enterprise-alerting-alert-rules-3"]
---

# Alert Rules

> Source: https://docs.getbifrost.ai/enterprise/alerting/alert-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Alert Rules: Budget targeting.

## Budget targeting

By default, a rule evaluates its CEL expression against every budget belonging to its scope. You can narrow evaluation to a specific budget by setting `target_type` to `"budget"` and `target_id` to the ID of the budget.

| Behavior | `target_type` | `target_id` |
| - | - | - |
| Evaluate all budgets in scope | Not set (or `null`) | Not set (or `null`) |
| Evaluate a specific budget | `"budget"` | The budget's ID |

When a target is set, only metrics for that specific budget are used. The budget usage percentage, absolute spend, and limit reflect that budget alone. Rate limit variables are still populated from the scope's active rate limits.

***

## Cooldowns

The cooldown prevents alert storms by suppressing repeat notifications after a rule fires. The cooldown window is measured from the latest successful send for the same rule, scope, and target. Live checks use Bifrost's shared key-value store; alert history is the durable source used to rebuild that state after startup or leadership changes.

* Default cooldown is 60 seconds. Set to `0` to disable suppression (every match produces a notification).
* The API accepts `cooldown_milliseconds`, which must be a whole-second value (multiple of 1000).
* `config.json` accepts `cooldown_seconds`, which is an integer in seconds.

Channels can add their own [per-channel cooldown](/enterprise/alerting/alert-channels#cooldowns) on top of the rule cooldown.

***

## Creating a rule

<Tabs group="setup-method">
  <Tab title="Web UI">
    Open **Alerting** in the Bifrost dashboard, go to the **Rules** tab, and click **Add Rule**.

    <Frame>
      <img src="https://mintcdn.com/bifrost/HslS6Gg1HF3v4n9-/media/alerting/alerting-rules-list.png?fit=max&auto=format&n=HslS6Gg1HF3v4n9-&q=85&s=215e9bccc3d24c2efce1cf8b60ff4910" alt="Alert Rules list showing rule name, scope, and condition columns" width="3411" height="1951" data-path="media/alerting/alerting-rules-list.png" />
    </Frame>

    1. Enter a **Rule Name** and optional **Description**.
    2. Choose a **Scope Type** and select the **Scope** entity (Virtual Key, Team, or Customer).
    3. Set **Evaluate On** to `Any Budget`, or choose a specific budget to target it directly.
    4. Select one or more **Channels** to notify.

    <Frame>
      <img src="https://mintcdn.com/bifrost/HslS6Gg1HF3v4n9-/media/alerting/alerting-create-rule.png?fit=max&auto=format&n=HslS6Gg1HF3v4n9-&q=85&s=d94e32b805ed33c6eef4eb7bea4440c9" alt="Create Alert Rule dialog showing name, scope type, evaluate on, and channel fields" width="3411" height="1951" data-path="media/alerting/alerting-create-rule.png" />
    </Frame>

    5. Build the **Condition** with the rule builder - add individual conditions or nested rule groups, and combine them with `AND` / `OR`. The field dropdown offers six metrics: **Budget Used %**, **Budget Spent (\$)**, **Request Limit Used %**, **Token Limit Used %**, **Request Usage**, and **Token Usage**. For absolute limits (`budget_limit`, `request_limit`, `token_limit`) or other CEL expressions the builder doesn't expose, use the [API](#creating-a-rule) or [config.json](#configjson) tab instead.
