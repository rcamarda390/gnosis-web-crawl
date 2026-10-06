---
title: "Alerting: Top-level fields"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/alerting.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Alerting: Top-level fields."
relates_to: ["bifrost-deployment-guides-config-json-alerting", "bifrost-deployment-guides-config-json-alerting-3"]
---

# Alerting

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/alerting.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Alerting: Top-level fields.

## Top-level fields

| Field | Type | Default | Description |
| - | - | - | - |
| `history_retention_days` | integer | `365` | Days to retain alert history. Set `0` to disable retention pruning. |
| `evaluation_interval_seconds` | integer | `60` | Seconds between rule evaluations. Use `5` to `10` for one-minute budget or rate-limit reset windows. |
| `webhook_network` | object | See below | Outbound URL validation controls for webhook-based channels. |
| `channels` | array | `[]` | Declarative notification destinations. |
| `rules` | array | `[]` | Declarative CEL rules evaluated against governance metrics. |

<Note>
  Alerting samples the current governance counters at this interval. Keep `evaluation_interval_seconds` comfortably below the shortest configured budget or rate-limit reset duration so a brief threshold breach is observed before governance resets the counter.
</Note>

### Webhook network controls

```json theme={null}
{
  "alerting": {
    "webhook_network": {
      "allow_http": false,
      "allow_private_network": false
    }
  }
}
```

| Field | Default | Description |
| - | - | - |
| `allow_http` | `false` | Allow Slack, Microsoft Teams, and generic webhook channels to use `http://` URLs. PagerDuty always uses its fixed HTTPS endpoint. |
| `allow_private_network` | `false` | Allow webhook destinations on RFC1918 private networks. Link-local and unspecified addresses remain blocked. |

<Warning>
  Keep both webhook network controls disabled for production unless you are intentionally sending alerts to trusted internal endpoints. Enabling them weakens TLS and SSRF protections.
</Warning>

***

## Channels

Each channel needs a stable `id`, a display `name`, a `type`, an `enabled` flag, and a type-specific `config`.

| Field | Required | Description |
| - | - | - |
| `id` | Yes | Stable channel ID. Rules reference this ID in `channel_ids`. |
| `name` | Yes | Operator-facing channel name. |
| `description` | No | Optional description. |
| `type` | Yes | `slack`, `microsoft_teams`, `pagerduty`, or `webhook`. |
| `enabled` | Yes | Whether this channel can receive notifications. |
| `cooldown_seconds` | No | Minimum seconds between sends for this channel. Set `0` for no channel-level cooldown. |
| `config` | Conditional | Required for every supported channel type. |

### Channel config

Credential and endpoint fields support `env.VAR_NAME` references. Bifrost resolves the value from the process environment at startup.

| Channel type | Required config | Notes |
| - | - | - |
| `slack` | Exactly one of `webhook_url` or `url` | Slack incoming webhook URL. |
| `microsoft_teams` | Exactly one of `webhook_url` or `url` | Teams incoming webhook or Workflows URL. |
| `pagerduty` | Exactly one of `routing_key` or `integration_key` | PagerDuty Events API v2 integration key. |
| `webhook` | Exactly one of `url` or `webhook_url` | Generic webhook URL. Optional `headers` values also support `env.VAR_NAME`. |

<Note>
  For each alias pair, provide exactly one key. For example, use either `webhook_url` or `url` for Slack, not both.
</Note>

```json theme={null}
{
  "alerting": {
    "channels": [
      {
        "id": "teams-ops",
        "name": "Ops Teams",
        "type": "microsoft_teams",
        "enabled": true,
        "config": {
          "webhook_url": "env.TEAMS_WEBHOOK_URL"
        }
      },
      {
        "id": "pagerduty-prod",
        "name": "Production PagerDuty",
        "type": "pagerduty",
        "enabled": true,
        "config": {
          "routing_key": "env.PAGERDUTY_ROUTING_KEY"
        }
      }
    ]
  }
}
```

***
