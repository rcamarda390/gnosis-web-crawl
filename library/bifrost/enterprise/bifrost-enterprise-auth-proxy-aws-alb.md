---
title: "AWS ALB (Application Load Balancer)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/auth-proxy/aws-alb.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use AWS ALB (Application Load Balancer)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-auth-proxy-aws-alb-2.md
---

# AWS ALB (Application Load Balancer)

> Source: https://docs.getbifrost.ai/enterprise/auth-proxy/aws-alb.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS ALB (Application Load Balancer).

> Front Bifrost Enterprise with an AWS Application Load Balancer as an identity-aware proxy that authenticates every request before it reaches Bifrost.

An identity-aware proxy (IAP) sits in front of Bifrost and authenticates the user *before* the request ever reaches it. The proxy validates identity, then injects a signed token header on every request. Bifrost verifies that token against the proxy's own keys and authenticates the user from its claims - no interactive login redirect happens at Bifrost itself.

This guide covers [AWS Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/listener-authenticate-users.html) with its built-in authenticate-oidc action. The ALB authenticates users against your identity provider (or Amazon Cognito) and forwards a signed x-amzn-oidc-data header - an ES256 JWT signed by AWS's regional key - to Bifrost. Bifrost validates it against the regional public-key endpoint and pins it to the ARN of your load balancer.

> [!NOTE]
>
> The auth proxy fronts an existing identity provider already configured in Bifrost. Set up your IdP first ([Okta](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-oidc.md), [Entra](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-oidc.md), [Generic OIDC](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-generic-oidc-oidc.md), etc.), then enable the Identity-Aware Proxy on that same provider.

## How it works

1. A user requests a Bifrost URL served through an ALB listener rule that has an authenticate-oidc action.
2. The ALB authenticates the user against your configured identity provider and only forwards the request once authentication succeeds.
3. The ALB forwards the request to Bifrost with the x-amzn-oidc-data header - a short-lived ES256 JWT signed by AWS's regional key, carrying the user's claims.
4. Bifrost reads the JWT's kid, fetches the matching public key from https://public-keys.auth.elb.<region>.amazonaws.com/<kid>, validates the signature, confirms the token's signer matches your ALB ARN, and resolves the user from the token's identity claim (email by default).

Because Bifrost validates the proxy's token (not the IdP's), both the dashboard and the inference APIs are protected by the same upstream authentication layer.

> [!WARNING]
>
> When the proxy header is absent, Bifrost falls back to the IdP login - so if Bifrost is reachable directly (bypassing the ALB), a client can skip authentication via ALB but will be asked to login through the configured IDP.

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
> Full mode requires the IdP claims used for mapping (e.g. groups) to be present in the x-amzn-oidc-data token. The ALB includes the claims returned by your IdP's userinfo/ID token - confirm your group or role claim is among them before using full mode, or role and team mapping will not match and login will be denied.

## Prerequisites

* An Application Load Balancer fronting your Bifrost deployment, with an authenticate-oidc action on the listener rule
* The ARN of that load balancer and its AWS region
* An identity provider already configured in Bifrost under User Provisioning
