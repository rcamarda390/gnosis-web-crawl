---
title: "Cloudflare ZTNA (Access)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/auth-proxy/cloudflare-ztna.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Cloudflare ZTNA (Access)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-auth-proxy-cloudflare-ztna-2.md
---

# Cloudflare ZTNA (Access)

> Source: https://docs.getbifrost.ai/enterprise/auth-proxy/cloudflare-ztna.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Cloudflare ZTNA (Access).

> Front Bifrost Enterprise with Cloudflare Access (Zero Trust) as an identity-aware proxy that authenticates every request before it reaches Bifrost.

An identity-aware proxy (IAP) sits in front of Bifrost and authenticates the user *before* the request ever reaches it. The proxy validates identity, then injects a signed token header on every request. Bifrost verifies that token against the proxy's own keys and authenticates the user from its claims - no interactive login redirect happens at Bifrost itself.

This guide covers [Cloudflare Access](https://www.cloudflare.com/zero-trust/products/access/) (part of Cloudflare's Zero Trust / ZTNA platform). Cloudflare authenticates users against your identity provider and forwards a signed Cf-Access-Jwt-Assertion header (an RS256 JWT) to Bifrost. Bifrost validates it against your Cloudflare team domain's JWKS and binds it to your application's audience (AUD) tag.

> [!NOTE]
>
> The auth proxy fronts an existing identity provider already configured in Bifrost. Set up your IdP first ([Okta](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-oidc.md), [Entra](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-oidc.md), [Generic OIDC](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-generic-oidc-oidc.md), etc.), then enable the Identity-Aware Proxy on that same provider.

## How it works

1. A user requests a Bifrost URL protected by a Cloudflare Access application.
2. Cloudflare authenticates the user against your configured identity provider and enforces your Access policies.
3. Cloudflare forwards the request to Bifrost with the Cf-Access-Jwt-Assertion header - a short-lived RS256 JWT signed by your team domain.
4. Bifrost validates the token's signature against https://<team>.cloudflareaccess.com/cdn-cgi/access/certs, checks the audience (AUD) tag, and resolves the user from the token's identity claim (email by default).

Because Bifrost validates the proxy's token (not the IdP's), both the dashboard and the inference APIs are protected by the same upstream authentication layer.

> [!WARNING]
>
> When the proxy header is absent, Bifrost falls back to the IDP login - so if Bifrost is reachable directly (bypassing Cloudflare), a client can skip your Access policies and will fallback to the configured IDP on Bifrost.

## Modes

The auth proxy runs in one of two modes:

| Mode | What it does | When to use |
| - | - | - |
| Login only *(default)* | Validates identity and authenticates an already-provisioned user (looked up by the configured identity claim, email by default). No role, team, or business unit is derived from the token. The user's existing role (e.g. from SCIM) governs dashboard access. | You provision users and roles via SCIM or interactive OIDC login, and only want the proxy to handle authentication. |
| Full | Validates the token and runs attribute → role / team / business-unit mapping from its claims, exactly like an interactive login. | You want role and team assignments derived from the proxy token itself. |

> [!NOTE]
>
> Login-only never creates users and rejects an identity that isn't already provisioned. A user without a role can't sign in to the dashboard but remains a valid authenticated identity for inference endpoints.

> [!WARNING]
>
> Full mode requires the IdP claims used for mapping (e.g. groups) to be passed through into the Cloudflare Access token. If those claims aren't present in the proxy token, role and team mapping will not match and login will be denied. Configure claim pass-through in your Cloudflare Access application before using full mode.

## Prerequisites

* A Cloudflare Zero Trust account with Access enabled
* Your Bifrost deployment reachable through Cloudflare (proxied DNS / tunnel)
* An identity provider already configured in Bifrost under User Provisioning
