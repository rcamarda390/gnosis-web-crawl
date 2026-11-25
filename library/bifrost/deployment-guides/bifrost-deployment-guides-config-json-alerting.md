---
title: "Alerting"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/alerting.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Alerting."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-alerting-2.md
---

# Alerting

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/alerting.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Alerting.

> Configure Bifrost Enterprise alert channels, rules, evaluation frequency, history retention, and webhook network controls in config.json

> [!NOTE]
>
> Alerting is an enterprise-only feature and requires the enterprise Bifrost image.

The alerting block lets you seed alert channels and CEL-based alert rules directly in config.json. Rules evaluate governance metrics, such as budget usage and rate limit usage, and send notifications to Slack, Microsoft Teams, PagerDuty, or generic webhooks.

Use this page when you want alerting to be managed as code. For the UI workflow and runtime concepts, see [Alerting](by-subject/bifrost/enterprise/bifrost-enterprise-alerting-overview.md), [Alert Rules](by-subject/bifrost/enterprise/bifrost-enterprise-alerting-alert-rules.md), [Alert Channels](by-subject/bifrost/enterprise/bifrost-enterprise-alerting-alert-channels.md), and [Alert History](by-subject/bifrost/enterprise/bifrost-enterprise-alerting-alert-history.md).

> [!NOTE]
>
> Alert rules reference governance scopes and budgets by ID. Define the referenced virtual keys, teams, customers, budgets, and rate limits under [governance](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance.md), or create them through the Web UI or API before the rule is evaluated.

## Quick example

This example creates one Slack channel, one generic webhook channel, and two rules: one budget alert for a virtual key and one request-rate-limit alert for a team.

```json theme={null}
{
  "alerting": {
    "history_retention_days": 365,
    "evaluation_interval_seconds": 10,
    "webhook_network": {
      "allow_http": false,
      "allow_private_network": false
    },
    "channels": [
      {
        "id": "slack-platform",
        "name": "Platform Slack",
        "type": "slack",
        "enabled": true,
        "config": {
          "webhook_url": "env.SLACK_WEBHOOK_URL"
        },
        "cooldown_seconds": 60
      },
      {
        "id": "ops-webhook",
        "name": "Ops webhook",
        "type": "webhook",
        "enabled": true,
        "config": {
          "url": "env.ALERT_WEBHOOK_URL",
          "headers": {
            "X-Alert-Token": "env.ALERT_WEBHOOK_TOKEN"
          }
        }
      }
    ],
    "rules": [
      {
        "id": "vk-budget-80",
        "name": "Virtual key budget at 80%",
        "enabled": true,
        "scope_type": "virtual_key",
        "scope_id": "vk-platform",
        "cel_expression": "budget_usage_percent >= 80.0",
        "channel_ids": ["slack-platform"],
        "cooldown_seconds": 300
      },
      {
        "id": "team-requests-90",
        "name": "Team request limit at 90%",
        "enabled": true,
        "scope_type": "team",
        "scope_id": "team-platform",
        "cel_expression": "rate_limit_request_usage_percent >= 90.0",
        "channel_ids": ["slack-platform", "ops-webhook"],
        "notify_once_per_reset_cycle": true
      }
    ]
  }
}
```
