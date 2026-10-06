---
title: "Alerting: Clustering behavior"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/alerting/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Alerting: Clustering behavior."
relates_to: ["bifrost-enterprise-alerting-overview", "bifrost-enterprise-alerting-overview-2"]
---

# Alerting

> Source: https://docs.getbifrost.ai/enterprise/alerting/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Alerting: Clustering behavior.

## Clustering behavior

When Bifrost runs as a [cluster](/enterprise/clustering), only the leader node evaluates rules and dispatches notifications. Successful-send state is shared through the cluster key-value store. A newly elected leader recovers and reconciles that state before its first scheduled dispatch. When a node loses leadership, its alerting engine stops until leadership is regained.

No additional configuration is required; leader-aware alerting activates automatically in cluster mode.

***

## Configuration

Webhook network behavior is configured through the `alerting` section of `config.json`. Channels and rules can also be managed via the Web UI or API.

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

For declaring channels and rules statically in `config.json`, see the relevant pages: [Alert Rules](/enterprise/alerting/alert-rules#configjson) and [Alert Channels](/enterprise/alerting/alert-channels#configjson).

### Configuration fields

| Field | Type | Default | Description |
| - | - | - | - |
| `webhook_network.allow_http` | boolean | `false` | When `true`, permits `http://` URLs for Slack, Microsoft Teams, and generic webhook channels. PagerDuty always uses its fixed HTTPS endpoint. |
| `webhook_network.allow_private_network` | boolean | `false` | When `true`, permits webhook destinations on RFC1918 private networks. Link-local and unspecified addresses remain blocked. |

<Warning>
  Leaving `webhook_network.allow_http` and `webhook_network.allow_private_network` at `false` is strongly recommended. Enabling these weakens SSRF and TLS protections. See [Alert Channels](/enterprise/alerting/alert-channels#security) for details.
</Warning>

***

## Next steps

<CardGroup cols={2}>
  <Card title="Alert Channels" icon="megaphone" href="/enterprise/alerting/alert-channels">
    Configure where alerts are delivered: Slack, Microsoft Teams, PagerDuty, and webhooks.
  </Card>

  <Card title="Alert Rules" icon="gavel" href="/enterprise/alerting/alert-rules">
    Define the conditions, scopes, and channels that trigger alerts.
  </Card>

  <Card title="Alert History" icon="clock-rotate-left" href="/enterprise/alerting/alert-history">
    Review delivered notifications, skipped alerts, and failed delivery attempts.
  </Card>
</CardGroup>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
