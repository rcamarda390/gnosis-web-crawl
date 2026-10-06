---
title: "Alerting"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/alerting/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Alerting."
relates_to: ["bifrost-enterprise-alerting-overview-2"]
---

# Alerting

> Source: https://docs.getbifrost.ai/enterprise/alerting/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Alerting.

> Define CEL-based alert rules over governance metrics and dispatch notifications to Slack, Microsoft Teams, PagerDuty, and webhooks when budgets or rate limits cross your thresholds.

## Overview

**Alerting** in Bifrost Enterprise evaluates [CEL](https://github.com/google/cel-spec) expressions against live governance metrics - budgets and rate limits - and dispatches notifications through [alert channels](/enterprise/alerting/alert-channels) when a threshold is crossed. Rules are scoped to virtual keys, teams, or customers and can optionally target a specific budget.

Every evaluation and delivery attempt is recorded in [alert history](/enterprise/alerting/alert-history) so you can audit what fired, what was skipped by cooldowns, and what failed to deliver.

Open **Alerting** in the Bifrost dashboard to manage rules, channels, and history.

<Frame>
  <img src="https://mintcdn.com/bifrost/HslS6Gg1HF3v4n9-/media/alerting/alerting-rules-list.png?fit=max&auto=format&n=HslS6Gg1HF3v4n9-&q=85&s=215e9bccc3d24c2efce1cf8b60ff4910" alt="Alert Rules list in the Bifrost dashboard showing rule name, scope, and condition columns" width="3411" height="1951" data-path="media/alerting/alerting-rules-list.png" />
</Frame>

### Key features

| Feature | Description |
| - | - |
| **CEL-based rules** | Express conditions as CEL expressions over governance metrics, including compound conditions with `&&` and `\|\|`. |
| **Governance scopes** | Scope rules to a specific virtual key, team, or customer. |
| **Budget targeting** | Optionally target a specific budget ID so the rule only evaluates against that budget. |
| **Multiple channels** | Notify Slack, Microsoft Teams, PagerDuty, or any HTTP webhook. |
| **Periodic evaluation** | Rules are evaluated on a 60-second sweep against current governance snapshots. |
| **Leader-aware** | In a cluster, only the leader evaluates and dispatches, avoiding duplicate alerts. |
| **Cooldowns** | Per-rule and optional per-channel cooldowns prevent alert storms. |
| **Alert history** | Every evaluation outcome is recorded with the rule, scope, metrics, and delivery status. |

***

## How it works

Bifrost evaluates alert rules on a periodic sweep and dispatches notifications subject to cooldowns.

<Steps>
  <Step title="Governance snapshots are collected">
    The alert engine reads the current governance state - budget consumption and rate limit usage - from the in-memory governance store. This includes per-budget spend versus its limit and per-rate-limit request and token usage versus their configured maximums.
  </Step>

  <Step title="Rules are evaluated">
    Each enabled rule's CEL expression is evaluated against the governance metrics for its scope. If the rule has a `target_type` of `"budget"` and a specific `target_id`, only metrics for that budget are used. If no target is specified, the expression is evaluated against every budget in the scope.
  </Step>

  <Step title="Cooldowns are applied">
    When a rule matches, its cooldown suppresses repeat notifications for the same rule, scope, and target. Bifrost checks compact successful-send state in the shared key-value store. Channels can define their own optional cooldown on top of the rule cooldown.
  </Step>

  <Step title="Notifications are dispatched">
    The rule's channels are notified. Every outcome - `sent`, `failed`, or `skipped` - is written to [alert history](/enterprise/alerting/alert-history).
  </Step>
</Steps>

***
