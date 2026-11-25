---
title: "Generic OIDC Proxy"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/auth-proxy/generic-proxy.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Generic OIDC Proxy."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-auth-proxy-generic-proxy-2.md
---

# Generic OIDC Proxy

> Source: https://docs.getbifrost.ai/enterprise/auth-proxy/generic-proxy.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Generic OIDC Proxy.

> Front Bifrost Enterprise with any OIDC-based identity-aware proxy that injects a signed JWT header on every request.

Bifrost's identity-aware proxy support isn't limited to Cloudflare Access. Any upstream authenticating reverse proxy that presents an OIDC-style JWT in a request header - validated against a JWKS endpoint (or OIDC discovery) - can authenticate users for Bifrost. This covers proxies such as [oauth2-proxy](https://oauth2-proxy.github.io/oauth2-proxy/), [Pomerium](https://www.pomerium.com/), Google IAP-style gateways, service-mesh sidecars, and API gateways with JWT injection.

> [!NOTE]
>
> The auth proxy fronts an existing identity provider already configured in Bifrost. Set up your IdP first ([Okta](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-oidc.md), [Generic OIDC](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-generic-oidc-oidc.md), etc.), then enable the Identity-Aware Proxy on that same provider. If you're using Cloudflare, follow the dedicated [Cloudflare ZTNA](by-subject/bifrost/enterprise/bifrost-enterprise-auth-proxy-cloudflare-ztna.md) guide instead.

## How it works

1. The proxy authenticates the user against your identity provider.
2. It forwards the request to Bifrost with a signed OIDC JWT in a header you choose (e.g. X-Forwarded-Assertion).
3. Bifrost validates the token's signature against the configured JWKS URL, or discovers it from the issuer via <issuer>/.well-known/openid-configuration.
4. Bifrost enforces the expected audience, then resolves the user from the identity claim (email by default).

The token is validated against the proxy's keys - not the IdP's - so both the dashboard and the inference APIs are protected by the same upstream layer.

> [!WARNING]
>
> When the configured header is absent, Bifrost falls back to the IDP login - so if Bifrost is reachable directly (bypassing the proxy), a client can skip the proxy's access policy. Restrict network access so Bifrost is only reachable through the proxy (private network, service mesh, or firewall allowlist), and configure the proxy to strip any client-supplied assertion header before injecting its own signed token.

## Modes

The proxy runs in one of two modes:

| Mode | What it does | When to use |
| - | - | - |
| Login only *(default)* | Validates identity and authenticates an already-provisioned user (looked up by the configured identity claim, email by default). No role, team, or business unit is derived from the token. | You provision users and roles via SCIM or interactive OIDC login. |
| Full | Validates the token and runs attribute → role / team / business-unit mapping from its claims. | You want role and team assignments derived from the proxy token. |

> [!WARNING]
>
> Full mode requires the IdP claims used for mapping (e.g. groups) to be present in the proxy token. Configure your proxy to pass those claims through, otherwise role and team mapping will not match and login will be denied.

## Prerequisites

* An identity-aware proxy that injects a signed OIDC JWT header on every request
* The proxy's issuer URL (and, optionally, an explicit JWKS URL)
* The audience (aud) value the proxy stamps on its tokens
* An identity provider already configured in Bifrost under User Provisioning
* Bifrost [roles](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md) created for any roles you plan to map (full mode)

## Step 1: Configure your proxy

1. Protect the Bifrost domain

Place the proxy in front of your Bifrost deployment so it authenticates every request to the dashboard and API surface, then forwards the request upstream to Bifrost.

2. Inject a signed JWT header

Configure the proxy to add a signed OIDC JWT to a request header - for example X-Forwarded-Assertion. Note the exact header name; you'll enter it in Bifrost.

3. Set an audience and pass through claims

Ensure the proxy stamps a stable aud (audience) claim that binds the token to Bifrost. For full mode, also include the IdP group/role claims you plan to map on.
