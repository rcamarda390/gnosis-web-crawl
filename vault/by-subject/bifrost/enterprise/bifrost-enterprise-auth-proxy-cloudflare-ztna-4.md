---
title: "Cloudflare ZTNA (Access): Configuration reference"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/auth-proxy/cloudflare-ztna.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Cloudflare ZTNA (Access): Configuration reference."
relates_to: ["bifrost-enterprise-auth-proxy-cloudflare-ztna", "bifrost-enterprise-auth-proxy-cloudflare-ztna-3"]
---

# Cloudflare ZTNA (Access)

> Source: https://docs.getbifrost.ai/enterprise/auth-proxy/cloudflare-ztna.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Cloudflare ZTNA (Access): Configuration reference.

## Configuration reference

The Identity-Aware Proxy is stored as an `authProxy` block on the SSO provider's configuration. Fields marked **string (secret)** below accept a plain-text value, an `env.VAR_NAME` reference, or a `vault.path/to/secret` reference; `enabled`, `provider`, `mode`, and `allowedAudiences` are plain values.

The `authProxy` block lives inside your SSO provider's `config` under the top-level `scim_config`, alongside that provider's own fields:

```json theme={null}
{
  "scim_config": {
    "enabled": true,
    "provider": "okta",
    "config": {
      ...
      "authProxy": {
        "enabled": true,
        "provider": "cloudflare-access",
        "mode": "login_only",
        "issuerUrl": "https://<team>.cloudflareaccess.com",
        "audience": "<app aud>"
      }
    }
  }
}
```

| Field | Type | Required | Description |
| - | - | - | - |
| `enabled` | boolean | Yes | Turns the identity-aware proxy on. |
| `provider` | string | No | `cloudflare-access` (default), `generic`, or `aws-alb`. |
| `mode` | string | No | `login_only` (default) or `full`. |
| `issuerUrl` | string (secret) | Yes | Cloudflare team domain, e.g. `https://<team>.cloudflareaccess.com`. Must be `https`. |
| `audience` | string (secret) | Yes\* | The application AUD tag that binds the token to this application. |
| `allowedAudiences` | string\[] | No | Accept any of several AUD tags instead of a single `audience`. |
| `headerName` | string (secret) | No | Override the request header. Defaults to `Cf-Access-Jwt-Assertion`. |
| `jwksUrl` | string (secret) | No | Override the JWKS URL. Derived from the team domain (`/cdn-cgi/access/certs`) when blank. |
| `userIdClaim` | string (secret) | No | Token claim used as the user identity. Defaults to `email`. |

<Note>
  \*Either `audience` or a non-empty `allowedAudiences` is required - an unbound token would be accepted across applications. All URLs must use `https`.
</Note>

***

## Troubleshooting

### Every request returns 401 Unauthorized

**Cause:** The token signature or audience check failed.
**Fix:** Confirm the **Team domain (issuer)** exactly matches your Cloudflare team URL and that the **Application AUD tag** matches the value on the Access application's Overview tab. Both must be for the *same* application.

### Users get 403 "not provisioned" in login-only mode

**Cause:** Login-only mode never creates users; the identity isn't in Bifrost yet.
**Fix:** Provision the user first via SCIM or a one-time interactive login, or switch the provider to **Full** mode so users are provisioned from the token.

### Role/team mapping doesn't apply in full mode

**Cause:** The mapping claims (e.g. `groups`) aren't present in the Cloudflare Access token.
**Fix:** Enable claim pass-through in your Cloudflare Access identity provider settings (see [Step 2](#step-2%3A-pass-through-idp-claims-full-mode-only)).

***

## Next steps

* **[AWS ALB](./aws-alb)** - front Bifrost with an AWS Application Load Balancer
* **[Generic OIDC proxy](./generic-proxy)** - front Bifrost with any OIDC-based identity-aware proxy
* **[RBAC](../rbac)** - define the roles the proxy authenticates against
* **[User provisioning](../user-provisioning)** - SCIM and OIDC provider setup

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
