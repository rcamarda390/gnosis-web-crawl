---
title: "Alert Channels: Cooldowns"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/alerting/alert-channels.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Alert Channels: Cooldowns."
relates_to: ["bifrost-enterprise-alerting-alert-channels", "bifrost-enterprise-alerting-alert-channels-3"]
---

# Alert Channels

> Source: https://docs.getbifrost.ai/enterprise/alerting/alert-channels.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Alert Channels: Cooldowns.

## Cooldowns

Each channel can define an optional cooldown that applies on top of the rule's cooldown. When a channel is within its cooldown window, matched alerts that would have been delivered through that channel are recorded as `skipped` in [alert history](/enterprise/alerting/alert-history) with reason `"channel_cooldown"`.

* A channel cooldown of `0` means no additional suppression beyond the rule cooldown.
* The API accepts `cooldown_milliseconds`, which must be a multiple of 1000.
* `config.json` accepts `cooldown_seconds`, a whole-second integer.

***

## Security

All channels enforce network safety controls:

* **HTTPS by default.** Slack, Microsoft Teams, and generic webhook channels require HTTPS unless `webhook_network.allow_http` is `true`. PagerDuty always uses its fixed HTTPS Events API endpoint.
* **SSRF protection.** RFC1918 private-network destinations are blocked unless `webhook_network.allow_private_network` is `true`. Loopback destinations such as `localhost` are permitted for local development. Link-local and unspecified addresses remain blocked regardless of this setting.
* **Header sanitization.** Sensitive outbound headers are stripped from webhook requests: `authorization`, `connection`, `content-length`, `cookie`, `host`, `proxy-authorization`, `set-cookie`, `te`, `trailer`, `transfer-encoding`, `upgrade`.

<Warning>
  Enabling `allow_http` or `allow_private_network` weakens TLS or SSRF protections. Only enable these for trusted internal or air-gapped networks.
</Warning>

***

## Creating a channel

<Tabs group="setup-method">
  <Tab title="Web UI">
    Open **Alerting** in the Bifrost dashboard, go to the **Channels** tab, and click **Add Channel**.

    <Frame>
      <img src="https://mintcdn.com/bifrost/HslS6Gg1HF3v4n9-/media/alerting/alerting-channels-list.png?fit=max&auto=format&n=HslS6Gg1HF3v4n9-&q=85&s=596af653d0bf1fe3952d18b97f233d8b" alt="Alert Channels list showing name, type, cooldown, and status columns" width="3411" height="1951" data-path="media/alerting/alerting-channels-list.png" />
    </Frame>

    1. Enter a **Channel Name** and optional **Description**.
    2. Select a **Channel Type**: Slack, Microsoft Teams, PagerDuty, or Webhook.
    3. Provide the type-specific configuration (webhook URL, routing key, etc.).
    4. Optionally set a **Channel Cooldown** and, for webhooks, **Custom Headers**.

    <Frame>
      <img src="https://mintcdn.com/bifrost/HslS6Gg1HF3v4n9-/media/alerting/alerting-create-channel.png?fit=max&auto=format&n=HslS6Gg1HF3v4n9-&q=85&s=375cffa520920f0e674802cb1a0e3bff" alt="Create Alert Channel dialog showing name, channel type, and Slack webhook URL fields" width="3411" height="1951" data-path="media/alerting/alerting-create-channel.png" />
    </Frame>

    5. Click **Create Channel**.
  </Tab>

  <Tab title="API">
    All endpoints are under `/api/alerting/`.

    | Method | Endpoint | Description |
    | - | - | - |
    | `GET` | `/channels` | List channels (config redacted). |
    | `GET` | `/channels/{id}` | Get a channel by ID. |
    | `POST` | `/channels` | Create a channel. |
    | `PUT` | `/channels/{id}` | Update a channel. |
    | `DELETE` | `/channels/{id}` | Delete a channel and detach it from all rules. |
