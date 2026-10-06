---
title: "Alert Channels: Creating a channel (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/alerting/alert-channels.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Alert Channels: Creating a channel (cont. 1)."
relates_to: ["bifrost-enterprise-alerting-alert-channels", "bifrost-enterprise-alerting-alert-channels-2"]
---

# Alert Channels

> Source: https://docs.getbifrost.ai/enterprise/alerting/alert-channels.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Alert Channels: Creating a channel (cont. 1).

## Creating a channel (cont. 1)

    ```bash theme={null}
    curl -X POST https://your-bifrost-gateway/api/alerting/channels \
      -H "Authorization: Bearer $API_KEY" \
      -H "Content-Type: application/json" \
      -d '{
        "name": "Engineering Slack",
        "type": "slack",
        "config": { "webhook_url": "https://hooks.slack.com/services/T000/B000/XXXX" }
      }'
    ```

    To create a webhook with a per-channel cooldown:

    ```bash theme={null}
    curl -X POST https://your-bifrost-gateway/api/alerting/channels \
      -H "Authorization: Bearer $API_KEY" \
      -H "Content-Type: application/json" \
      -d '{
        "name": "Custom Webhook",
        "type": "webhook",
        "config": {
          "url": "https://hooks.example.com/alerts",
          "headers": { "X-API-Key": "secret" }
        },
        "cooldown_milliseconds": 60000
      }'
    ```
  </Tab>

  <Tab title="config.json">
    <span id="configjson" />

    Channels can be declared statically in the `alerting` section of `config.json`. Changes are reconciled on gateway reload.

## Creating a channel (cont. 2)

    ```json theme={null}
    {
      "alerting": {
        "channels": [
          {
            "id": "slack-prod",
            "name": "Production Slack",
            "type": "slack",
            "enabled": true,
            "config": {
              "webhook_url": "https://hooks.slack.com/services/xxx"
            },
            "cooldown_seconds": 60
          },
          {
            "id": "pagerduty-critical",
            "name": "On-call PagerDuty",
            "type": "pagerduty",
            "enabled": true,
            "config": {
              "routing_key": "abc123..."
            }
          },
          {
            "id": "generic-webhook",
            "name": "Custom Webhook",
            "type": "webhook",
            "enabled": true,
            "config": {
              "url": "https://my-service.example.com/alerts",
              "headers": {
                "X-Trace-ID": "value"
              }
            }
          }
        ]
      }
    }
    ```
  </Tab>
</Tabs>

***

## Next steps

<CardGroup cols={2}>
  <Card title="Alert Rules" icon="gavel" href="/enterprise/alerting/alert-rules">
    Attach channels to rules and define trigger conditions.
  </Card>

  <Card title="Alert History" icon="clock-rotate-left" href="/enterprise/alerting/alert-history">
    Review delivery outcomes for every channel.
  </Card>
</CardGroup>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
