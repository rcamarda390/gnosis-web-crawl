---
title: "Webhooks: Setting up a webhook endpoint"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/webhooks.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Webhooks: Setting up a webhook endpoint."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks-3.md
---

# Webhooks

> Source: https://tailscale.com/docs/features/webhooks.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhooks: Setting up a webhook endpoint.

## Setting up a webhook endpoint

Webhooks apply to a tailnet. If one user creates a webhook, other [Owner, Admin, Network admin, or IT admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) users in the tailnet can modify or delete it. If a webhook is created by a user who is later removed or suspended from your tailnet, the webhook will still work.

1. Open the [Webhooks](https://console.tailscale.com/admin/settings/webhooks) page of the admin console.

2. Select Add endpoint.

3. In the Add endpoint page:

   1. For Webhook URL, provide the endpoint for your webhook. The endpoint URL must use the HTTPS protocol, and must use either port 80 or port 443.

   2. (Optional) For Destination, select the destination for the endpoint. Tailscale will send your webhook events in the format expected by the destination. (If you enter a Discord or Slack URL for Webhook URL, then the Destination field will be grayed out with the respective destination selected.)

The webhooks 'Webhook URL' UI in the admin console

      Choose None if you are using the general Tailscale format for the events.

   3. Select the event categories or events you want to receive as notifications.

      A category is a set of related events. For example, the Tailnet Management category contains events related to node actions and [tailnet policy file][docs-policy-syntax] updates. If you select a category, you will be subscribed to any new events that Tailscale adds to the category in the future.

      If you don't want to use categories, you can select specific events.

The webhooks 'Events' UI in the admin console

   4. Select Add endpoint.

4. On the subsequent Webhook secret popup, select Copy to copy the newly-created webhook secret. After you close the Webhook secret page, you won't be able to copy the secret again. Also, note that Tailscale-generated webhook secrets are case-sensitive.

   > Note:
   >
   > Store the webhook secret securely.

5. Select Done.

   Your webhook endpoint is now configured.

## Setting up a webhook endpoint (cont. 1)

6. To ensure your webhook is configured correctly and can receive events from Tailscale, [test your webhook][ar-testing-your-webhook].

## Events

You can subscribe to the following events:

| Category                | Event                                 | Description                                                                                                                                                                                  |
| ----------------------- | ------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Device misconfiguration | exitNodeIPForwardingNotEnabled      | [Exit node][docs-exit-nodes] has [IP forwarding][docs-exit-nodes-linux-advertise] disabled.                                                                                                  |
| Device misconfiguration | subnetIPForwardingNotEnabled        | [Subnet][docs-subnets] has [IP forwarding][docs-subnets-linux-ip-forwarding] disabled.                                                                                                       |
| Tailnet management      | nodeApproved                        | Node was approved.                                                                                                                                                                           |
| Tailnet management      | nodeAuthorized (deprecated)         | Node was authorized. This event is deprecated and is replaced by nodeApproved. Your endpoint will continue to receive this event until you turn it off.                                    |
| Tailnet management      | nodeCreated                         | Node was created.                                                                                                                                                                            |
