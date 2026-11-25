---
title: "Trust credentials: Scopes (cont. 5)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/trust-credentials.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Trust credentials: Scopes (cont. 5)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-trust-credentials.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-trust-credentials-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-trust-credentials-5.md
---

# Trust credentials

> Source: https://tailscale.com/docs/reference/trust-credentials.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Trust credentials: Scopes (cont. 5).

## Scopes (cont. 5)

POST /api/v2/tailnet/{tailnet}/webhooks
PATCH, DELETE /api/v2/webhooks/{endpointId}
POST /api/v2/webhooks/{endpointId}/test
POST /api/v2/webhooks/{endpointId}/rotate

log\_streaming:read

The credential has access to read log streaming configurations and their status.

GET /api/v2/tailnet/{tailnet}/logging/{logType}/stream
GET /api/v2/tailnet/{tailnet}/logging/{logType}/stream/status

log\_streaming

The credential has access to read or modify log streaming configurations and check their status.
device\_invites and policy\_file are required when configuring log streaming to a private endpoint.

Endpoints from log\_streaming:read

PUT, DELETE /api/v2/tailnet/{tailnet}/logging/{logType}/stream
POST /api/v2/tailnet/{tailnet}/aws-external-id
POST /api/v2/tailnet/{tailnet}/aws-external-id/{id}/validate-aws-trust-policy

logs:configuration:read

The credential has access to read configuration audit logs.

GET /api/v2/tailnet/{tailnet}/logging/configuration

logs:network:read

The credential has access to read network flow logs.

GET /api/v2/tailnet/{tailnet}/logging/network
GET /api/v2/tailnet/{tailnet}/settings (for network logging only)

logs:network

The credential has access to read network flow logs and modify their settings.

Endpoints from logs:network:read

PATCH /api/v2/tailnet/{tailnet}/settings (for network logging only)

account\_settings:read

The credential has access to read tailnet contacts.

GET /api/v2/tailnet/{tailnet}/contacts

account\_settings

The credential has access to read or modify tailnet contacts, and to resend verification emails.

Endpoints from account\_settings:read

PATCH /api/v2/tailnet/{tailnet}/contacts/{contactType}
POST /api/v2/tailnet/{tailnet}/contacts/{contactType}/resend-verification-email

feature\_settings:read

The credential has access to read posture integrations and tailnet feature settings.

## Scopes (cont. 6)

GET /api/v2/tailnet/{tailnet}/posture/integrations
GET /api/v2/posture/integrations/{integrationId}
GET /api/v2/tailnet/{tailnet}/settings (except network logging, HTTPS certificates, and policy management)

feature\_settings

The credential has access to read or modify posture integrations and tailnet feature settings.

Endpoints from feature\_settings:read

POST /api/v2/tailnet/{tailnet}/posture/integrations
PATCH, DELETE /api/v2/posture/integrations/{integrationId}
PATCH /api/v2/tailnet/{tailnet}/settings (except network logging, HTTPS certificates, and policy management)

networking\_settings:read

The credential has access to read the HTTPS certificates setting.

GET /api/v2/tailnet/{tailnet}/settings (for HTTPS certificates only)

networking\_settings

The credential has access to read or modify the HTTPS certificates setting.

Endpoints from networking\_settings:read

PATCH /api/v2/tailnet/{tailnet}/settings (for HTTPS certificates only)

When new Tailscale capabilities are provided, we will add them to existing scopes where applicable. That means a scope is *not* restricted to only access of APIs that existed at the time the credential was initially authorized. A scope will contain additional access where it makes sense for new or updated capabilities.

You can find [documentation for the Tailscale API on our website][co-api].

## Revoke a trust credential

1. Open the [Trust credentials](https://console.tailscale.com/admin/settings/trust-credentials) page of the admin console.

2. Find the credential that you want to delete and select Revoke.

3. Select Revoke to confirm you want to revoke the credential.

When you revoke a trust credential, any active API access tokens that the credential created are also revoked.

Revoking a trust credential does not revoke auth keys or child trust credentials that it created. These credentials remain valid until they expire or you revoke them separately. If you revoke a compromised trust credential, review your configuration audit logs for credentials that list its client ID as the actor. Then revoke each active child credential.
