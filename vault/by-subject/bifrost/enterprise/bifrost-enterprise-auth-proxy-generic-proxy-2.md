---
title: "Generic OIDC Proxy: Step 2: Enable the Identity-Aware Proxy in Bifrost"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/auth-proxy/generic-proxy.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Generic OIDC Proxy: Step 2: Enable the Identity-Aware Proxy in Bifrost."
relates_to: ["bifrost-enterprise-auth-proxy-generic-proxy", "bifrost-enterprise-auth-proxy-generic-proxy-3"]
---

# Generic OIDC Proxy

> Source: https://docs.getbifrost.ai/enterprise/auth-proxy/generic-proxy.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Generic OIDC Proxy: Step 2: Enable the Identity-Aware Proxy in Bifrost.

## Step 2: Enable the Identity-Aware Proxy in Bifrost

<Steps>
  <Step title="Open your provider's configuration">
    Go to **Governance** → **User Provisioning**, open the identity provider you want to front, and continue to the **Provider Configuration** step. The **Identity-Aware Proxy (IAP)** section appears there.
  </Step>

  <Step title="Enable the proxy and select Generic OIDC proxy">
    Toggle **Identity-Aware Proxy (IAP)** on, then set **Proxy** to **Generic OIDC proxy**. The **Header name**, **Issuer URL**, and **Audience** fields appear below, along with the **Mode** selector.
  </Step>

  <Step title="Fill in the proxy fields">
    | Field | Value |
    | - | - |
    | **Header name** | The request header carrying the proxy-signed JWT, e.g. `X-Forwarded-Assertion`. **Required** for a generic proxy. |
    | **Issuer URL** | The proxy token issuer (`iss` claim). Bifrost discovers the JWKS via `<issuer>/.well-known/openid-configuration` unless you override it. Must be `https`. |
    | **Audience** | The expected `aud` claim binding the token to Bifrost. |

    Under **Advanced**, you can supply an explicit **JWKS URL** (skips OIDC discovery) and change the **identity claim** (defaults to `email`).
  </Step>

  <Step title="Choose a mode and save">
    Pick **Login only** or **Full** (see [Modes](#modes)), then save.

    IAP changes on an already-enabled provider - turning IAP on or off, or editing the header, issuer, JWKS, audience, or mode - are hot-reloaded and take effect immediately (and propagate to peer nodes in a cluster).
  </Step>
</Steps>

***

## Configuration reference

The Identity-Aware Proxy is stored as an `authProxy` block on the SSO provider's configuration. Fields marked **string (secret)** below accept a plain-text value, an `env.VAR_NAME` reference, or a `vault.path/to/secret` reference; `enabled`, `provider`, `mode`, and `allowedAudiences` are plain values.

The `authProxy` block lives inside your SSO provider's `config` under the top-level `scim_config`, alongside that provider's own fields:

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
| `enabled` | boolean | Yes | Turns the identity-aware proxy on. |
| `provider` | string | Yes | Set to `generic`. |
| `mode` | string | No | `login_only` (default) or `full`. |
| `headerName` | string (secret) | Yes | Request header carrying the proxy-signed JWT. |
| `issuerUrl` | string (secret) | Yes | Token issuer (`iss`). Used for OIDC discovery of the JWKS. Must be `https`. |
| `jwksUrl` | string (secret) | No | Explicit JWKS URL. Skips OIDC discovery when set. Must be `https`. |
| `audience` | string (secret) | Yes\* | Expected `aud` claim binding the token to Bifrost. |
| `allowedAudiences` | string\[] | No | Accept any of several audiences instead of a single `audience`. |
| `userIdClaim` | string (secret) | No | Token claim used as the user identity. Defaults to `email`. |

<Note>
  \*Either `audience` or a non-empty `allowedAudiences` is required - an unbound token would be accepted across applications. All URLs must use `https`.
</Note>

***
