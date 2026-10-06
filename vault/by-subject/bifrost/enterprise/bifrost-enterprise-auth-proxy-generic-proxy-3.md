---
title: "Generic OIDC Proxy: Troubleshooting"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/auth-proxy/generic-proxy.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Generic OIDC Proxy: Troubleshooting."
relates_to: ["bifrost-enterprise-auth-proxy-generic-proxy", "bifrost-enterprise-auth-proxy-generic-proxy-2"]
---

# Generic OIDC Proxy

> Source: https://docs.getbifrost.ai/enterprise/auth-proxy/generic-proxy.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Generic OIDC Proxy: Troubleshooting.

## Troubleshooting

### Every request returns 401 Unauthorized

**Cause:** Signature, issuer, or audience validation failed.
**Fix:** Confirm the **Header name** matches what your proxy injects, the **Issuer URL** matches the token's `iss` claim, and the **Audience** matches the token's `aud`. If OIDC discovery can't reach the issuer, set an explicit **JWKS URL** under Advanced.

### The header is ignored and normal login is used instead

**Cause:** Bifrost only uses the proxy path when the configured header is present. A missing or misnamed header falls back to the standard bearer/cookie flow.
**Fix:** Verify the exact header name (case-insensitive) and that the proxy sets it on every request.

### Users get 403 "not provisioned" in login-only mode

**Cause:** Login-only mode never creates users.
**Fix:** Provision the user via SCIM or a one-time interactive login, or use **Full** mode.

***

## Next steps

* **[Cloudflare ZTNA (Access)](./cloudflare-ztna)** - front Bifrost with Cloudflare Zero Trust
* **[AWS ALB](./aws-alb)** - front Bifrost with an AWS Application Load Balancer
* **[RBAC](../rbac)** - define the roles the proxy authenticates against
* **[User provisioning](../user-provisioning)** - SCIM and OIDC provider setup

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
