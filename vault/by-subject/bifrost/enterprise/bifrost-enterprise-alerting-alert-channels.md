---
title: "Alert Channels"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/alerting/alert-channels.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Alert Channels."
relates_to: ["bifrost-enterprise-alerting-alert-channels-2"]
---

# Alert Channels

> Source: https://docs.getbifrost.ai/enterprise/alerting/alert-channels.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Alert Channels.

> Configure where Bifrost Enterprise delivers alerts - Slack, Microsoft Teams, PagerDuty, or any HTTP webhook - with encrypted configuration, SSRF protection, and per-channel cooldowns.

## Overview

An **alert channel** is a notification destination. When an [alert rule](/enterprise/alerting/alert-rules) triggers, Bifrost dispatches a notification to each channel attached to that rule. Channel configuration (URLs, keys, headers) is encrypted at rest.

## Channel types

| Type | `type` value | Required config key | Payload format |
| - | - | - | - |
| **Slack** | `slack` | `webhook_url` (or `url`) | Slack Block Kit message with header and message section. |
| **Microsoft Teams** | `microsoft_teams` | `webhook_url` (or `url`) | Adaptive Card (28 KB payload limit). |
| **PagerDuty** | `pagerduty` | `routing_key` (or `integration_key`) | PagerDuty Events API v2 event. |
| **Webhook** | `webhook` | `url` (or `webhook_url`) | Generic JSON payload. |

Every channel also accepts an optional `name`, an optional `description`, and an optional per-channel cooldown.

***

## Slack

Create a Slack [incoming webhook](https://api.slack.com/messaging/webhooks) and provide its URL.

| Field | Type | Required | Description |
| - | - | - | - |
| `webhook_url` | string | Yes | Slack incoming webhook URL (HTTPS). Also accepted as `url`. |

```json theme={null}
{
  "name": "Engineering Slack",
  "type": "slack",
  "config": {
    "webhook_url": "https://hooks.slack.com/services/T000/B000/XXXX"
  }
}
```

Notifications are sent as Block Kit messages. Each message includes a header block showing the rule name and a section block containing the alert details in a markdown code block.

***

## Microsoft Teams

Provide a Teams incoming webhook or Workflows URL.

| Field | Type | Required | Description |
| - | - | - | - |
| `webhook_url` | string | Yes | Teams webhook URL (HTTPS). Also accepted as `url`. |

```json theme={null}
{
  "name": "Platform Teams",
  "type": "microsoft_teams",
  "config": {
    "webhook_url": "https://prod-00.westus.logic.azure.com/workflows/XXXX"
  }
}
```

Notifications are sent as Adaptive Cards. Teams enforces a **28 KB** payload limit.

***

## PagerDuty

Use a PagerDuty service integration key (routing key) from an Events API v2 integration.

| Field | Type | Required | Description |
| - | - | - | - |
| `routing_key` | string | Yes | PagerDuty Events API v2 integration (routing) key. Also accepted as `integration_key`. |

```json theme={null}
{
  "name": "On-call",
  "type": "pagerduty",
  "config": {
    "routing_key": "R0XXXXXXXXXXXXXXXXXXXXXXXX"
  }
}
```

Events are sent via the PagerDuty Events API v2 with `event_action: "trigger"`, severity `"warning"`, and a deduplication key derived from the rule ID, scope, and target so repeated triggers update the same incident. The source field is set to `"Bifrost Alerting"`.

***

## Webhook

Send a generic JSON payload to any HTTPS endpoint.

| Field | Type | Required | Description |
| - | - | - | - |
| `url` | string | Yes | Destination URL. HTTPS required unless `allow_http` is enabled in `webhook_network` config. Also accepted as `webhook_url`. |
| `headers` | object | No | Additional HTTP headers to send. Sensitive headers are stripped (see [Security](#security)). |

```json theme={null}
{
  "name": "Internal webhook",
  "type": "webhook",
  "config": {
    "url": "https://hooks.example.com/alerts",
    "headers": {
      "X-API-Key": "your-secret"
    }
  }
}
```

### Webhook payload

```json theme={null}
{
  "event": "alert.triggered",
  "timestamp": "2026-06-11T12:00:00Z",
  "rule": { "id": "rule_123", "name": "Budget at 80%" },
  "scope": { "type": "virtual_key", "id": "vk-abc" },
  "cel_expression": "budget_usage_percent >= 80.0",
  "input": {
    "budget_usage_percent": 91.2,
    "budget_spent": 456.0,
    "budget_limit": 500.0,
    "scope_type": "virtual_key",
    "scope_id": "vk-abc",
    "target_type": "budget",
    "target_id": "budget-a"
  },
  "message": "Alert matched: Budget at 80%\nScope: virtual_key/vk-abc\nTarget: budget/budget-a\nExpression: budget_usage_percent >= 80.0\nValues: budget_limit=500, budget_spent=456, budget_usage_percent=91.2"
}
```

***
