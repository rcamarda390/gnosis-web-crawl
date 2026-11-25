---
title: "Claude Desktop: 2b. Authenticate with SSO (cont. 2)"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-desktop.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Claude Desktop: 2b. Authenticate with SSO (cont. 2)."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-desktop.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-desktop-3.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-desktop-5.md
---

# Claude Desktop

> Source: https://docs.getbifrost.ai/cli-agents/claude-desktop.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Claude Desktop: 2b. Authenticate with SSO (cont. 2).

## 2b. Authenticate with SSO (cont. 2)

> [accordion] Okta
>
> Okta doesn't allow one app to be both a Web app and a Native app, so create a separate Native application for Claude Desktop:
>
> 1. In the Okta Admin Console, create an OIDC - OpenID Connect app of type Native Application, with the Authorization Code and Refresh Token grant types.
> 2. Pick a fixed port, for example 53180, and add the sign-in redirect URI http://127.0.0.1:53180/callback. Okta matches redirect URIs exactly, including the port.
> 3. Assign the app to the same users and groups as your Bifrost SSO app, and add the same groups claim, so role and team mapping resolve the same way.
> 4. In Claude Desktop, set Client ID to the Native app's client ID, Issuer URL to your Okta issuer (for example https://<your-org>.okta.com, not the /.well-known/openid-configuration URL), and Redirect port to 53180.
>
> Bifrost checks the audience only if you set an Audience in its Okta configuration. Either leave it unset, or set it to the Native app's client ID.

> [accordion] Other OIDC providers
>
> Register a public (native) client with the authorization code grant and PKCE, and the redirect URI http://127.0.0.1:<port>/callback (set the same port as Redirect port if your provider needs an exact match). Use the issuer of the IdP configured in Bifrost. If your Bifrost SSO configuration sets an audience, the token's audience must match it; by default, the ID token's audience is the client ID you register here.

2. Configure Claude Desktop

In Developer → Configure Third-Party Inference…, in the Connection section:

## 2b. Authenticate with SSO (cont. 3)

| Field | Value |
| - | - |
| Inference provider | Gateway |
| Gateway base URL | https://<your-bifrost-host>/anthropic |
| Credential kind | Interactive sign-in |
| Gateway SSO IdP (OIDC) → Client ID | From step 1 |
| Gateway SSO IdP (OIDC) → Issuer URL | From step 1 |
| Gateway SSO IdP (OIDC) → Scopes | Leave empty for the default (openid profile email offline_access) |
| Gateway SSO IdP (OIDC) → Redirect port | Empty for Entra ID; your fixed port for Okta |

Click Apply Changes, then Save & Restart. Users then see Sign in to your organization, sign in through the browser, and return to the app. If the session expires or is revoked under your IdP's policy, the app prompts them to sign in again.

See Anthropic's [single sign-on guide](https://claude.com/docs/third-party/claude-desktop/gateway#single-sign-on-with-your-identity-provider) for the full reference.

## Why You Only See Anthropic Models

When you list models through the gateway, you'll notice that only Claude-family models show up in Claude Desktop — even though Bifrost is configured with models from many providers.

This is expected. Claude Desktop deliberately displays only its own Claude-family models, and quietly hides everything else returned by the gateway. It is a client-side decision made by the Claude Desktop app — it is not a limitation or misconfiguration on the Bifrost side. Bifrost returns every model you've allowed (you can confirm this by calling its list-models endpoint directly); the app simply chooses not to show the non-Claude ones in its picker.

If you need to use non-Claude models from Bifrost in Claude tooling, route through the Code tab instead (configured in the Setup section above), where model tiers can be pinned or aliased to any provider.
