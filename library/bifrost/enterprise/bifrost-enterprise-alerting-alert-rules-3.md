---
title: "Alert Rules: Creating a rule (cont. 2)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/alerting/alert-rules.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Alert Rules: Creating a rule (cont. 2)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-alerting-alert-rules.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-alerting-alert-rules-2.md
---

# Alert Rules

> Source: https://docs.getbifrost.ai/enterprise/alerting/alert-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Alert Rules: Creating a rule (cont. 2).

## Creating a rule (cont. 2)

> [tab] config.json
>
> Rules and channels can be declared statically in the alerting section of config.json. Changes are reconciled on gateway reload.
>
> ```json theme={null}
> {
>   "alerting": {
>     "rules": [
>       {
>         "id": "budget-80-percent",
>         "name": "Budget at 80%",
>         "description": "Alert when any budget exceeds 80%",
>         "enabled": true,
>         "scope_type": "virtual_key",
>         "scope_id": "vk-123",
>         "cel_expression": "budget_usage_percent >= 80.0",
>         "channel_ids": ["slack-prod"],
>         "cooldown_seconds": 300
>       },
>       {
>         "id": "rate-limit-alert",
>         "name": "Request rate limit at 80%",
>         "enabled": true,
>         "scope_type": "team",
>         "scope_id": "team-456",
>         "cel_expression": "rate_limit_request_usage_percent >= 80.0",
>         "channel_ids": ["slack-prod", "generic-webhook"]
>       },
>       {
>         "id": "specific-budget-alert",
>         "name": "Budget A at 90%",
>         "enabled": true,
>         "scope_type": "virtual_key",
>         "scope_id": "vk-123",
>         "target_type": "budget",
>         "target_id": "budget-a",
>         "cel_expression": "budget_usage_percent >= 90.0",
>         "channel_ids": ["pagerduty-critical"]
>       }
>     ]
>   }
> }
> ```

## Next steps

> [card] [Alert Channels](by-subject/bifrost/enterprise/bifrost-enterprise-alerting-alert-channels.md)
>
> Configure the destinations a rule notifies.

> [card] [Alert History](by-subject/bifrost/enterprise/bifrost-enterprise-alerting-alert-history.md)
>
> Review which rules fired and why.
