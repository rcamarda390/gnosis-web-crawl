---
title: "Alert History"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/alerting/alert-history.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Alert History."
relates_to: ["bifrost-enterprise-alerting-alert-history-2"]
---

# Alert History

> Source: https://docs.getbifrost.ai/enterprise/alerting/alert-history.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Alert History.

> Review delivered alert notifications, skipped alerts, and failed delivery attempts in Bifrost Enterprise.

## Overview

Bifrost records every alert evaluation outcome in **alert history**. Each record captures the rule that was evaluated, the scope and target, the metric values at evaluation time, the delivery channel (if applicable), and the outcome status.

Alert history is stored in the configured logs store. PostgreSQL and ClickHouse logs stores both support history writes, filtering, and recovery of alert state. With ClickHouse, Bifrost creates an `enterprise_alert_history` table with the configured `history_retention_days` TTL.

Bifrost uses its shared key-value store for live rule cooldown, channel cooldown, and reset-cycle checks. After startup or a leadership change, the alerting engine bulk-loads only the latest relevant `sent` timestamps and reset-cycle identities from history before it can dispatch alerts. Normal evaluation sweeps do not query alert history for each rule or channel.

With ClickHouse, a cold recovery performs an immediate read and a delayed second read before dispatch starts. This allows replicated ClickHouse tables time to converge and reduces duplicate notifications after failover.

***

## Alert history records

Open **Alerting** in the Bifrost dashboard and select the **History** tab to review past alert activity.

<Frame>
  <img src="https://mintcdn.com/bifrost/HslS6Gg1HF3v4n9-/media/alerting/alerting-history-list.png?fit=max&auto=format&n=HslS6Gg1HF3v4n9-&q=85&s=699e02eb01ab31e4bff944b8cb6815ae" alt="Alert History table showing time, rule, channel, scope, and status columns with status and scope filters" width="3411" height="1951" data-path="media/alerting/alerting-history-list.png" />
</Frame>

Each history record contains:

| Field | Description |
| - | - |
| **Time** | When the evaluation was recorded. |
| **Rule** | The rule that was evaluated. |
| **Channel** | The channel that was notified, or empty for cooldown skips. |
| **Scope** | The scope type and ID the rule applied to. |
| **Target** | The budget target (`target_type` and `target_id`), if the rule targets one. |
| **Status** | Delivery outcome: `sent`, `failed`, or `skipped`. |

You can filter history by status, scope type, and channel type.

***

## Statuses

Each history record has one of three statuses:

| Status | Meaning |
| - | - |
| `sent` | The alert was successfully delivered to the channel. |
| `failed` | Delivery was attempted but failed (for example, network error or unsupported channel type). |
| `skipped` | The rule matched but delivery was suppressed by a cooldown. |

For skipped records, the `status_detail` field indicates the reason:

* `"skipped due to rule cooldown"` - the rule-level cooldown was active.
* `"skipped due to channel cooldown"` - the channel-level cooldown was active.

For failed records, the `status_detail` field contains the error (for example, `"delivery failed"` or `"unsupported alert channel type: ..."`).

***

## Evaluation input

Each history record stores the metric values that were evaluated. For a matched rule, this includes the specific values that caused the expression to evaluate to `true`. Example for a budget alert:

```json theme={null}
{
  "budget_usage_percent": 91.2,
  "budget_spent": 456.0,
  "budget_limit": 500.0,
  "request_usage": 0,
  "request_limit": 0,
  "token_usage": 0,
  "token_limit": 0,
  "scope_type": "virtual_key",
  "scope_id": "vk-abc",
  "target_type": "budget",
  "target_id": "budget-a"
}
```

***
