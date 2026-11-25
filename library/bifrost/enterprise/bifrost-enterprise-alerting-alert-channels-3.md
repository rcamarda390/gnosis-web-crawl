---
title: "Alert Channels: Creating a channel (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/alerting/alert-channels.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Alert Channels: Creating a channel (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-alerting-alert-channels.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-alerting-alert-channels-2.md
---

# Alert Channels

> Source: https://docs.getbifrost.ai/enterprise/alerting/alert-channels.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Alert Channels: Creating a channel (cont. 1).

## Creating a channel (cont. 1)

> [tab] config.json
>
> Channels can be declared statically in the alerting section of config.json. Changes are reconciled on gateway reload.
>
> ```json theme={null}
> {
>   "alerting": {
>     "channels": [
>       {
>         "id": "slack-prod",
>         "name": "Production Slack",
>         "type": "slack",
>         "enabled": true,
>         "config": {
>           "webhook_url": "https://hooks.slack.com/services/xxx"
>         },
>         "cooldown_seconds": 60
>       },
>       {
>         "id": "pagerduty-critical",
>         "name": "On-call PagerDuty",
>         "type": "pagerduty",
>         "enabled": true,
>         "config": {
>           "routing_key": "abc123..."
>         }
>       },
>       {
>         "id": "generic-webhook",
>         "name": "Custom Webhook",
>         "type": "webhook",
>         "enabled": true,
>         "config": {
>           "url": "https://my-service.example.com/alerts",
>           "headers": {
>             "X-Trace-ID": "value"
>           }
>         }
>       }
>     ]
>   }
> }
> ```

## Next steps

> [card] [Alert Rules](by-subject/bifrost/enterprise/bifrost-enterprise-alerting-alert-rules.md)
>
> Attach channels to rules and define trigger conditions.

> [card] [Alert History](by-subject/bifrost/enterprise/bifrost-enterprise-alerting-alert-history.md)
>
> Review delivery outcomes for every channel.
