---
title: "Trust credentials: Audit logging of API access token creation"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/trust-credentials.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Trust credentials: Audit logging of API access token creation."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-trust-credentials.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-trust-credentials-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-trust-credentials-6.md
---

# Trust credentials

> Source: https://tailscale.com/docs/reference/trust-credentials.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Trust credentials: Audit logging of API access token creation.

## Audit logging of API access token creation

In [configuration audit logging][docs-audit-logging], creating an access token records the action in your audit log. The log entry shows the trust credential's Client ID as the actor. It also includes the time when the API access token was created.

If you believe your trust credential has been compromised, [revoke the trust credential][ar-revoke-a-trust-credential] (and set up a new credential when you're ready). Review the configuration audit logs to check whether and how the credential and API access tokens were used during the period of compromise.

## Legacy scopes

> Note:
>
> As of November 14, 2024 new trust credentials will use the scopes listed in the [scopes section][ar-scopes]. Existing trust credentials using the below scopes, and keys generated using these credentials, are still valid.

Scopes define the permissions granted to API access tokens created by your credential application.

You can use the following scopes in Tailscale trust credentials:

Scope ID
Description
Allowed endpoints

all

The credential has complete access to the tailnet.
This scope is *not* restricted to only access of APIs that existed at the time the credential was initially authorized.
The all scope also grants access to new APIs created in the future.
The all and all:read scopes are the only scopes which can get a list of all access tokens which exist in the tailnet.

All endpoints, even endpoints which did not exist when the credential was initially authorized.
/api/v2/tailnet/{tailnet}/keys/{keyId} (for any key, not just itself)

all:read

The credential has read-only access to the tailnet.
This scope is *not* restricted to only read access of APIs that existed at the time the credential was initially authorized.
The all:read scope also grants read access to new APIs created in the future.
The all and all:read scopes are the only scopes which can get a list of all access tokens which exist in the tailnet.

All endpoints, even endpoints which did not exist when the credential was initially authorized.
/api/v2/tailnet/{tailnet}/keys/{keyId} (for any key, not just itself)

acl

The credential has access to read or modify the tailnet policy file.

/api/v2/tailnet/{tailnet}/devices
/api/v2/tailnet/{tailnet}/acl
/api/v2/tailnet/{tailnet}/acl/preview
/api/v2/tailnet/{tailnet}/acl/validate
/api/v2/tailnet/{tailnet}/keys/{keyId} (for itself only)
/api/v2/device/{deviceId}/attributes
/api/v2/device/{deviceId}/attributes/{attributeKey}

acl:read

The credential has access to read and validate the tailnet policy file.
