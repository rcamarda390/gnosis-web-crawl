---
title: "Generic OIDC Proxy: Step 2: Enable the Identity-Aware Proxy in Bifrost"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/auth-proxy/generic-proxy.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Generic OIDC Proxy: Step 2: Enable the Identity-Aware Proxy in Bifrost."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-auth-proxy-generic-proxy.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-auth-proxy-generic-proxy-3.md
---

# Generic OIDC Proxy

> Source: https://docs.getbifrost.ai/enterprise/auth-proxy/generic-proxy.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Generic OIDC Proxy: Step 2: Enable the Identity-Aware Proxy in Bifrost.

## Step 2: Enable the Identity-Aware Proxy in Bifrost

1. Open your provider's configuration

Go to Governance → User Provisioning, open the identity provider you want to front, and continue to the Provider Configuration step. The Identity-Aware Proxy (IAP) section appears there.

2. Enable the proxy and select Generic OIDC proxy

Toggle Identity-Aware Proxy (IAP) on, then set Proxy to Generic OIDC proxy. The Header name, Issuer URL, and Audience fields appear below, along with the Mode selector.

3. Fill in the proxy fields

| Field | Value |
| - | - |
| Header name | The request header carrying the proxy-signed JWT, e.g. X-Forwarded-Assertion. Required for a generic proxy. |
| Issuer URL | The proxy token issuer (iss claim). Bifrost discovers the JWKS via <issuer>/.well-known/openid-configuration unless you override it. Must be https. |
| Audience | The expected aud claim binding the token to Bifrost. |

Under Advanced, you can supply an explicit JWKS URL (skips OIDC discovery) and change the identity claim (defaults to email).

4. Choose a mode and save

Pick Login only or Full (see Modes), then save.

IAP changes on an already-enabled provider - turning IAP on or off, or editing the header, issuer, JWKS, audience, or mode - are hot-reloaded and take effect immediately (and propagate to peer nodes in a cluster).

## Configuration reference

The Identity-Aware Proxy is stored as an authProxy block on the SSO provider's configuration. Fields marked string (secret) below accept a plain-text value, an env.VAR_NAME reference, or a vault.path/to/secret reference; enabled, provider, mode, and allowedAudiences are plain values.

The authProxy block lives inside your SSO provider's config under the top-level scim_config, alongside that provider's own fields:

```json theme={null}
{
  "scim_config": {
    "enabled": true,
    "provider": "generic",
    "config": {
      ...
      "authProxy": {
        "enabled": true,
        "provider": "generic",
        "mode": "login_only",
        "headerName": "X-Forwarded-Assertion",
        "issuerUrl": "https://auth.company.com",
        "audience": "bifrost"
      }
    }
  }
}
```

| Field | Type | Required | Description |
| - | - | - | - |
| enabled | boolean | Yes | Turns the identity-aware proxy on. |
| provider | string | Yes | Set to generic. |
| mode | string | No | login_only (default) or full. |
| headerName | string (secret) | Yes | Request header carrying the proxy-signed JWT. |
| issuerUrl | string (secret) | Yes | Token issuer (iss). Used for OIDC discovery of the JWKS. Must be https. |
| jwksUrl | string (secret) | No | Explicit JWKS URL. Skips OIDC discovery when set. Must be https. |
| audience | string (secret) | Yes\* | Expected aud claim binding the token to Bifrost. |
| allowedAudiences | string\[] | No | Accept any of several audiences instead of a single audience. |
| userIdClaim | string (secret) | No | Token claim used as the user identity. Defaults to email. |

> [!NOTE]
>
> \*Either audience or a non-empty allowedAudiences is required - an unbound token would be accepted across applications. All URLs must use https.

## Troubleshooting

### Every request returns 401 Unauthorized

Cause: Signature, issuer, or audience validation failed.
Fix: Confirm the Header name matches what your proxy injects, the Issuer URL matches the token's iss claim, and the Audience matches the token's aud. If OIDC discovery can't reach the issuer, set an explicit JWKS URL under Advanced.

### The header is ignored and normal login is used instead

Cause: Bifrost only uses the proxy path when the configured header is present. A missing or misnamed header falls back to the standard bearer/cookie flow.
Fix: Verify the exact header name (case-insensitive) and that the proxy sets it on every request.

### Users get 403 "not provisioned" in login-only mode

Cause: Login-only mode never creates users.
Fix: Provision the user via SCIM or a one-time interactive login, or use Full mode.
