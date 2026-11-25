---
title: "Webhooks: Testing your webhook"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/webhooks.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Webhooks: Testing your webhook."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks-5.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks-7.md
---

# Webhooks

> Source: https://tailscale.com/docs/features/webhooks.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhooks: Testing your webhook.

## Testing your webhook

To ensure an endpoint is properly configured and able to receive events from Tailscale, you can send a test event:

1. Open the [Webhooks](https://console.tailscale.com/admin/settings/webhooks) page of the admin console.

2. Find the endpoint that you want to test, select the  menu to the right of the page, and select Test endpoint.

3. Select Send test event. If your webhook is configured correctly, within a few seconds your webhook endpoint should receive an event with type of "test".

## Retries for events that fail to send

Tailscale typically sends an event notification to a webhook within a few seconds of the event's occurrence. If an event notification fails to successfully send (such as when Tailscale receives a 3xx, 4xx, or 5xx error, or no response at all from your webhook endpoint), Tailscale will retry sending the event. For an event that fails to send, we'll retry sending the event hourly, up to a maximum of 24 hours.

## Updating subscribed events

1. Open the [Webhooks](https://console.tailscale.com/admin/settings/webhooks) page of the admin console.

2. Find the endpoint that you want to update, select the  menu to the right of the page, and select Edit.

3. Select the events you want to receive as notifications, and deselect those you don't want to receive.

4. Select Edit endpoint.

## Webhook secret

The webhook secret is a signing secret shared between Tailscale and the creator of the webhook endpoint, and is unique per endpoint. If this shared secret is compromised or leaked, whomever knows the secret can send fake events. If you suspect your secret is compromised, [create a new secret][docs-rotate-webhook-secret].

The webhook secret has no expiry.

## Rotating a webhook secret

Refer to [rotate a new webhook secret][docs-rotate-webhook-secret] to create a new webhook secret. After you create the new secret, update your webhook endpoint to use the new secret.

## Deleting an endpoint

1. Open the [Webhooks](https://console.tailscale.com/admin/settings/webhooks) page of the admin console.

2. Find the endpoint that you want to delete, select the  menu to the right of the page, and select Delete.

3. Select Delete endpoint to confirm you want to delete the endpoint.

## Using a new webhook for an existing endpoint

To add a new webhook (subscribed event) for an existing endpoint, [edit the endpoint][ar-updating-subscribed-events] instead of setting up a new endpoint.

## Audit logging of webhook actions

In [configuration audit logging][docs-audit-logging], an action will be recorded in your audit log whenever a webhook is created, deleted, or updated. The log entry will show who performed the action, and when the action occurred.
