---
title: "Claude Desktop: 2a. Authenticate with a Virtual Key (Direct)"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-desktop.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Claude Desktop: 2a. Authenticate with a Virtual Key (Direct)."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-desktop.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-desktop-2.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-desktop-4.md
---

# Claude Desktop

> Source: https://docs.getbifrost.ai/cli-agents/claude-desktop.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Claude Desktop: 2a. Authenticate with a Virtual Key (Direct).

## 2a. Authenticate with a Virtual Key (Direct)

Fill in the gateway fields to point Claude Desktop at Bifrost:

| Field | Value |
| - | - |
| Gateway base URL | https://<your-bifrost-host>/anthropic |
| Auth scheme | x-api-key or bearer (both work) |
| Gateway API key | Your Bifrost virtual key |

A few things to get right:

* Use the /anthropic path. Claude Desktop appends /v1/messages to the base URL, and Bifrost serves the Anthropic Messages API under /anthropic (so requests land on /anthropic/v1/messages).

* The virtual key is the credential. With either auth scheme, set the key to your Bifrost virtual key — Bifrost recognizes a virtual key sent as Authorization: Bearer <vk> or X-Api-Key: <vk>.

Configuring the gateway base URL, auth scheme, and API key in Claude Desktop

After saving, restart Claude Desktop so it picks up the gateway configuration.

## 2b. Authenticate with SSO

Instead of a static virtual key, you can set the gateway auth scheme to Interactive sign-in and have Claude Desktop authenticate against your identity provider. The Gateway base URL is the same as in 2a (https://<your-bifrost-host>/anthropic, including the /anthropic suffix) — only the auth scheme changes.

Configuring the gateway base URL, auth scheme, and API key in Claude Desktop through IdP

This will allow users to log in directly onto their Bifrost through the configured IdP.

> [!TIP]
>
> This is Anthropic's [Claude Desktop on 3P](https://claude.com/docs/third-party/claude-desktop/overview) with a gateway provider. For Anthropic's own walkthrough, see [Deploy Claude Desktop on 3P with an LLM gateway](https://claude.com/docs/third-party/claude-desktop/gateway), and in particular its [single sign-on section](https://claude.com/docs/third-party/claude-desktop/gateway#single-sign-on-with-your-identity-provider). The steps below cover what's specific to Bifrost.

With Interactive sign-in, Claude Desktop opens the browser to your identity provider's sign-in page, then sends the user's token to Bifrost as Authorization: Bearer <token> on every request, refreshing it in the background. Bifrost checks the token's signature and issuer against your SSO configuration, and its audience where that configuration defines one. It then attributes the request to the user and applies the user's access profile, budgets, and rate limits.

Before you start

## 2b. Authenticate with SSO (cont. 1)

* Bifrost Enterprise, with [SSO configured](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md). The token must come from the same identity provider.
* [enforce_auth_on_inference](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md) is on. With it on, a user Bifrost hasn't seen before is provisioned on their first request, the same way a dashboard login provisions them, and a user whose claims map to no role is refused. With it off, first-time users aren't provisioned, and a request whose token fails validation is let through without an identity.

1. Register Claude Desktop with your IdP

Claude Desktop signs in as a public client with PKCE. It sends no client secret, and it receives the sign-in callback on a loopback address.

> [accordion] Microsoft Entra ID
>
> Use the app registration Bifrost already uses for SSO, so the token's audience is Bifrost's own client ID:
>
> 1. In the [Microsoft Entra admin center](https://entra.microsoft.com), open App registrations and select the app Bifrost uses for SSO.
> 2. Under Authentication, select Add a platform → Mobile and desktop applications, and add the custom redirect URI http://127.0.0.1/callback. Use 127.0.0.1 (not localhost) and include /callback. This platform allows any local port, which Claude Desktop needs because it picks a free port at sign-in.
> 3. In Claude Desktop, set Client ID to the app's Application (client) ID and Issuer URL to https://login.microsoftonline.com/<tenant-id>/v2.0. Leave Redirect port empty.
>
> To use a separate app registration for Claude Desktop instead, set its client ID as the Audience in Bifrost's Entra configuration, because Bifrost always checks the audience on Entra ID tokens.
