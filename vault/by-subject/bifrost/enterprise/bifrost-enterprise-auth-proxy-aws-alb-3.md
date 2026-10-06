---
title: "AWS ALB (Application Load Balancer): Configuration reference"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/auth-proxy/aws-alb.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS ALB (Application Load Balancer): Configuration reference."
relates_to: ["bifrost-enterprise-auth-proxy-aws-alb", "bifrost-enterprise-auth-proxy-aws-alb-2"]
---

# AWS ALB (Application Load Balancer)

> Source: https://docs.getbifrost.ai/enterprise/auth-proxy/aws-alb.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS ALB (Application Load Balancer): Configuration reference.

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
        "provider": "aws-alb",
        "mode": "full",
        "expectedSigner": "arn:aws:elasticloadbalancing:us-east-1:123456789012:loadbalancer/app/my-alb/50dc6c495c0c9188"
      }
    }
  }
}
```

| Field | Type | Required | Description |
| - | - | - | - |
| `enabled` | boolean | Yes | Turns the identity-aware proxy on. |
| `provider` | string | No | Set to `aws-alb`. (`cloudflare-access` is the default; `generic` is the other option.) |
| `mode` | string | No | `login_only` (default) or `full`. |
| `expectedSigner` | string (secret) | Yes | The ALB ARN to pin the token's signer to. The regional key signs tokens for every ALB in the region, so this binds acceptance to your load balancer specifically. |
| `region` | string (secret) | No | Region for the public-key endpoint. Derived from the signer ARN when blank. |
| `publicKeyBaseUrl` | string (secret) | No | Override base URL for the public-key endpoint (keys are fetched from `<base>/<kid>`). Needed for partitions like GovCloud; must be `https`. |
| `headerName` | string (secret) | No | Override the request header. Defaults to `x-amzn-oidc-data`. |
| `userIdClaim` | string (secret) | No | Token claim used as the user identity. Defaults to `email`. |

## Configuration reference (cont. 1)

<Note>
  AWS ALB does not use `issuerUrl`, `jwksUrl`, or `audience` - those apply to the JWKS-based providers (Cloudflare Access and generic). The ALB token is validated by ES256 signature against the regional public key and pinned to `expectedSigner`.
</Note>

***

## Troubleshooting

### Every request returns 401 Unauthorized

**Cause:** The token signature or signer check failed.
**Fix:** Confirm **Expected signer (ALB ARN)** exactly matches your load balancer's ARN (including account ID and region), and that the region resolved from the ARN is where the ALB actually runs. If you set a custom **public-key base URL**, verify it's reachable and `https`.

### Users get 403 "not provisioned" in login-only mode

**Cause:** Login-only mode never creates users; the identity isn't in Bifrost yet.
**Fix:** Provision the user first via SCIM or a one-time interactive login, or switch the provider to **Full** mode so users are provisioned from the token.

### Role/team mapping doesn't apply in full mode

**Cause:** The mapping claims (e.g. `groups`) aren't present in the `x-amzn-oidc-data` token.
**Fix:** Enable the relevant claims/scopes on the ALB's OIDC provider so they're included in the token (see [Step 2](#step-2%3A-pass-through-idp-claims-full-mode-only)).

***

## Next steps

* **[Cloudflare ZTNA](./cloudflare-ztna)** - front Bifrost with Cloudflare Access instead
* **[Generic OIDC proxy](./generic-proxy)** - front Bifrost with any OIDC-based identity-aware proxy
* **[RBAC](../rbac)** - define the roles the proxy authenticates against
* **[User provisioning](../user-provisioning)** - SCIM and OIDC provider setup

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
