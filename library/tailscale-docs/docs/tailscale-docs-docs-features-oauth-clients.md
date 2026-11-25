---
title: "OAuth clients"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/oauth-clients.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use OAuth clients."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-oauth-clients-2.md
---

# OAuth clients

> Source: https://tailscale.com/docs/features/oauth-clients.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OAuth clients.

Last validated Jun 30, 2026

OAuth clients allow for ongoing access to the [Tailscale API][docs-api] using the [client credentials flow][xt-rfc-6749-4.4] of the [OAuth 2.0 protocol][xt-rfc-6749].

## How it works

You create an OAuth client that defines the [scopes][docs-trust-credentials-scopes] to allow when your client application uses the Tailscale API. An example scope is dns:read, which grants read-only access to a tailnet's DNS settings. Another example is the devices:core scope, which grants access to read and write the list of devices in the tailnet, authorize or remove machines, and manipulate tags on devices.

Tailscale restricts scopes to only the necessary Tailscale API endpoints needed for an operation. For example, tokens with the dns:read scope can access only the following Tailscale API endpoints:

* GET /api/v2/tailnet/{tailnet}/dns/nameservers
* GET /api/v2/tailnet/{tailnet}/dns/preferences
* GET /api/v2/tailnet/{tailnet}/dns/searchpaths
* GET /api/v2/tailnet/{tailnet}/keys/{keyId} (for itself only)

An OAuth client consists of a client ID and a client secret. When you create an OAuth client, Tailscale creates these for you. Within your client application, use the client ID and client secret to request an API access token from the [Tailscale OAuth token endpoint][ar-tailscale-oauth-token-endpoint]. You use the access token to make calls to the Tailscale API. The access token grants permission only for the scopes that you defined when you created the OAuth client.

An API access token expires after one hour. For continuous access, shortly before an API access token expires, request a new API access token from the Tailscale OAuth token endpoint.

OAuth client libraries in popular programming languages can handle the API access token generation and renewal.

The Tailscale OAuth implementation uses the [OAuth 2.0 protocol][xt-rfc-6749].

## Prerequisites

You need to be an [Owner, Admin, Network admin, or IT admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) of a tailnet to create, revoke, or delete OAuth clients.

Owners and Admins can create an OAuth client with any scope and any [tag][docs-tags] that is in the tailnet. Other users can create an OAuth client with only the scopes and tags for which they have permissions. For example, a Network admin cannot grant the devices:core scope, but an IT admin can.

## Setting up an OAuth client

1. Open the [Trust credentials](https://console.tailscale.com/admin/settings/trust-credentials) page of the admin console.

2. Select the Credential button.

3. Select OAuth.

4. Select the set of operations that can be performed with tokens created by the new OAuth client. For a given operation, select Read or Write. For a description of the operations, refer to [Scopes][docs-trust-credentials-scopes].

5. Select Generate credential.

6. In the Credential created page, you can access the new OAuth client's ID and secret. Copy both the client ID and secret, as you need them for your client code. Note that after you close the Credential created page, you won't be able to copy the secret again.

   > Note:
   >
   > Store the client secret securely.

The 'Generate OAuth client' page in the admin console

7. Select Done.

   Your OAuth client is now configured. Use the client ID and secret when you configure your OAuth client application. Note that Tailscale-generated OAuth client secrets are case-sensitive.

If a user creates an OAuth client, the OAuth client will continue to function and generate API access tokens even if the user no longer has access to the tailnet. Admins can access all configured OAuth clients in the [Trust credentials](https://console.tailscale.com/admin/settings/trust-credentials) page of the admin console.
