---
title: "Key and secret management: SCIM API keys"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/key-secret-management.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Key and secret management: SCIM API keys."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-key-secret-management.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-key-secret-management-3.md
---

# Key and secret management

> Source: https://tailscale.com/docs/reference/key-secret-management.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Key and secret management: SCIM API keys.

## SCIM API keys

A SCIM API key lets you authenticate an identity provider, such as [Microsoft Entra ID][docs-sso-entra-ai-scim-enable] and [Okta][docs-sso-okta-scim-enable-provisioning], and your tailnet for [user & group provisioning][docs-user-group-provisioning]. A single SCIM API key is used for an entire tailnet and is administered in the [User management](https://console.tailscale.com/admin/settings/user-management) page of the admin console. User & group provisioning must be enabled to generate the SCIM API key. If you do not have user & group provisioning enabled in your tailnet, the User & Group Provisioning section will not display in the admin console.

To create a SCIM API key, open the [User management](https://console.tailscale.com/admin/settings/user-management) page of the admin console and select Enable Provisioning. Copy the generated key to the clipboard, then add the key in your Microsoft Entra ID or Okta provisioning settings.

A SCIM API key should be revoked or regenerated when it is lost, the Microsoft Entra ID or Okta environment is compromised, or you've stopped using Microsoft Entra ID or Okta.

To revoke a SCIM API key, open the [User management](https://console.tailscale.com/admin/settings/user-management) page of the admin console, and select Manage keys. In the Provisioning keys dialog, select Revoke.

To generate a new SCIM API key, open the [User management](https://console.tailscale.com/admin/settings/user-management) page of the admin console, and select Manage keys. In the Provisioning keys dialog, select Generate new key.

## Webhook secrets

[Webhooks][docs-webhooks] let you subscribe to tailnet [events][docs-webhooks-events] that can automatically be sent to services such as Slack, Discord, and Mattermost. A webhook secret ensures webhook requests are coming from authorized users in the tailnet. You can generate, rotate, or delete webhook secrets for your endpoints in the [Webhooks](https://console.tailscale.com/admin/settings/webhooks) page of the admin console.

To create a webhook endpoint and secret, refer to [Setting up a webhook endpoint][docs-webhooks-webhook-secret].

To delete a webhook endpoint, refer to [Deleting an endpoint][docs-webhooks-deleting-an-endpoint]. When an endpoint is deleted, the secret is also deleted.

To generate a new secret for an existing webhook, refer to [Rotating a webhook secret][docs-webhooks-rotating-a-webhook-secret].

## Using logs and events

You can monitor your key and secret activity in the [Logs](https://console.tailscale.com/admin/logs) page of the admin consoles. For example, the "Create API key" event is generated when a new API access token or auth key is generated. You can also use [webhooks][docs-webhooks] for automatic notifications when a key status changes.

For more about logged events in general, refer to [Configuration audit logging][docs-audit-logging].

For more about the types of events related to keys that are logged, refer to [Audit logging events][docs-audit-logging-events].

For more about the types of available webhook events for key activity notifications, refer to [Webhook events][docs-webhooks-events].

## Key expiry

API access tokens, auth keys, and OAuth keys are generated with an expiry that you can adjust at the time they are generated. SCIM API keys and webhook endpoint secrets do not expire. As key expiry can vary across your different keys and types, make sure you are aware of the expiry day and provision accordingly for each key. For more information, refer to [Key expiry][docs-key-expiry].

## Secret scanning

To help mitigate accidental disclosure and prevent fraudulent use, Tailscale partners with several companies to provide secret scanning of source code repositories and other data sources to find leaked Tailscale keys. For more information, refer to [Secret scanning][docs-secret-scanning].
