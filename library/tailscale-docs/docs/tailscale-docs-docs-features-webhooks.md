---
title: "Webhooks"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/webhooks.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Webhooks."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks-2.md
---

# Webhooks

> Source: https://tailscale.com/docs/features/webhooks.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhooks.

Last validated Jan 5, 2026

> Note: This feature is available for [all plans](https://tailscale.com/pricing).

Webhooks let you subscribe to certain events on your Tailscale network and process the event notifications through an integration or app. For example, you could integrate Tailscale events with a Slack channel. If subscribed to an event such as adding a node, your webhook endpoint can send a message in a Slack channel anytime a node is added to your tailnet.

Tailscale events in a Slack channel

## How it works

You provide a webhook endpoint which can receive HTTPS POST requests for subscribed Tailscale events. The body of the request provides information about the event. It is up to you to determine how the webhook should process a notification. Tailscale typically sends an event notification to a webhook within a few seconds of the event's occurrence.

You create and manage webhook endpoints in the [Webhooks](https://console.tailscale.com/admin/settings/webhooks) page of the admin console.

Tailscale provides a digital signature for events that it sends, so you can verify whether an event was signed by a secret that is shared between you and Tailscale.

Webhook events are sent as JSON objects, with the format described in [events payload][ar-events-payload]. Optionally, you can configure webhooks to send events in a compatible format for the following destinations:

| Destination | Destination's webhook documentation                                            |
| ----------- | ------------------------------------------------------------------------------ |
| Discord     | [Intro to Discord webhooks][xt-discord-webhooks]                               |
| Google Chat | [Send messages to Google Chat with incoming webhooks][xt-google-chat-webhooks] |
| Mattermost  | [Mattermost webhooks][xt-mattermost-webhooks]                                  |
| Slack       | [Sending Slack messages using incoming webhooks][xt-slack-webhooks]            |

## Prerequisites

* You need a webhook endpoint which will process the Tailscale event notifications.

* Your webhook endpoint must be able to process HTTPS POST requests and must use either port 80 or port 443.

* You need to be an [Owner, Admin, Network admin, or IT admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) of a tailnet to create, modify, or delete webhooks.
