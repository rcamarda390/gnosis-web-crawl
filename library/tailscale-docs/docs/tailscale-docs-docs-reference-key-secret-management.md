---
title: "Key and secret management"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/key-secret-management.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Key and secret management."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-key-secret-management-2.md
---

# Key and secret management

> Source: https://tailscale.com/docs/reference/key-secret-management.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Key and secret management.

Last validated Jan 5, 2026

You can set up various types of keys and secrets for securely connecting to resources in your Tailscale network (known as a tailnet). This topic explains the fundamentals of managing each kind of key and secret that we provide.

For more in-depth information on tailnet security, refer to [Best practices to secure your tailnet][docs-security-hardening].

## Keys and secrets best practices

Ensure you keep your keys and secrets secure. Make sure to copy your keys and secrets into a password manager as soon as they are generated and displayed. The secrets will only be displayed once in their entirety. If you don't copy it down, you will need to generate a new key or secret.

Make sure you are aware of the key expiry for each key type, and manage them accordingly. [System for Cross-domain Identity Management (SCIM)][ln-what-is-scim] API keys and webhook endpoint secrets do not expire.

We strongly recommend that you use a secrets manager or consult with your cloud provider for directions for securely storing your keys and secrets. Do not store sensitive information such as an OAuth client or API access token in source control.

## Key prefixes

Each type of Tailscale-generated key contains a [key prefix][docs-key-prefixes] to help you distinguish the prefix type, such as tskey-api for API access tokens (sometimes called API keys) and tskey-auth for auth keys.

## Key and secret types

All Tailscale-generated keys and secrets are case-sensitive.

## API access tokens

[API access tokens][docs-api] let you grant access to applications in your tailnet using the Tailscale API. You can generate and revoke your API access tokens (keys) in the [Keys](https://console.tailscale.com/admin/settings/keys) page of the admin console.

To create an API access token, open the [Keys](https://console.tailscale.com/admin/settings/keys) page of the admin console, go to the API access tokens section, then select Generate access token.

To revoke an API access token, open the [Keys](https://console.tailscale.com/admin/settings/keys) page of the admin console, go to the API access tokens section, then select Revoke next to the token that you want to delete.

## Auth keys

[Auth keys][docs-auth-keys] let you authenticate a tagged device in your tailnet as an alternative to an interactive [single sign-on (SSO)][docs-sso-providers] session. You can generate and revoke auth keys in the [Keys](https://console.tailscale.com/admin/settings/keys) page of the admin console.

To create an auth key, refer to [Generating a key][docs-auth-keys-generating-a-key].

To revoke an auth key, refer to [Revoking a key][docs-auth-keys-revoke].

## OAuth clients

[OAuth clients][docs-oauth-clients] let you delegate and scope access for your Tailscale APIs. You can generate and revoke OAuth clients in the [Trust credentials](https://console.tailscale.com/admin/settings/trust-credentials) page of the admin console.

To create an OAuth key, refer to [Setting up an OAuth client][docs-oauth-clients-setup].

To revoke an OAuth key, refer to [Revoke a trust credential][docs-trust-credentials-revoke].
