---
title: "SSO using OIDC: Step 5: Configure Bifrost"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC: Step 5: Configure Bifrost."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-generic-oidc-oidc.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-generic-oidc-oidc-3.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC: Step 5: Configure Bifrost.

## Step 5: Configure Bifrost

1. Open User Provisioning and choose Generic OIDC

In your Bifrost dashboard, go to Governance → User Provisioning.

Select Generic OIDC Provider and click Next.

Bifrost Choose Provider screen with Generic OIDC Provider selected

Select Generic OIDC Provider from the list of identity providers.

2. If your IdP is on a private network, add a trusted network

Skip this step if your IdP is reachable on the public internet.

A self-hosted IdP on 10.x, 172.16-31.x, or 192.168.x is blocked by that guard until you explicitly trust its range, and discovery fails with an error like:

```
Invalid issuer URL: access to IP 10.20.4.11 is not allowed
Invalid issuer URL: host idp.internal.company.com resolves to a disallowed address 10.20.4.11
```

On the Provider Configuration screen, click Trusted Networks → Add network, then enter:

| Field | Value |
| - | - |
| IP or CIDR | The range your IdP resolves to - e.g. 10.20.0.0/16. A bare IP such as 192.168.1.50 is treated as a single host (/32, or /128 for IPv6). |
| Description | Optional label, e.g. On-prem Keycloak |

Add the range before clicking Discover endpoints - the allowlist is read at discovery time.

Bifrost Generic OIDC Provider Configuration screen with a Trusted Networks button above the Issuer URL field

The Trusted Networks control on the Provider Configuration screen, shown for self-hostable providers.

To remove a range later, reopen the same Trusted Networks sheet and delete the row.

You can also declare the allowlist in config.json instead of the dashboard:

```json theme={null}
{
  "scim_config": {
    "enabled": true,
    "provider": "generic",
    "trusted_networks": [{ "cidr": "10.20.0.0/16", "description": "On-prem Keycloak" }],
    "config": { "...": "provider fields" }
  }
}
```

Or, on Helm:

```yaml theme={null}
bifrost:
  scim:
    enabled: true
    provider: "generic"
    trustedNetworks:
      - cidr: "10.20.0.0/16"
        description: "On-prem Keycloak"
```

## Step 5: Configure Bifrost (cont. 1)

Declaring the key makes the file own the whole list: it replaces whatever is stored, and an explicit [] clears ranges added from the dashboard. Omit the key entirely to leave dashboard-managed ranges alone.

3. Fill in the provider configuration

Enter the credentials you copied in Step 3:

| Field | Value |
| - | - |
| Issuer URL | Your IdP's OIDC issuer URL (no trailing slash) |
| Client ID | Application Client ID |
| Client Secret | Application Client Secret |
| Audience | Optional - the expected aud claim. Defaults to Client ID. |

Click Discover endpoints to auto-fill the authorize, token, and userinfo endpoints from your issuer's discovery document. Then click Verify & Next.

Bifrost Provider Configuration form showing Issuer URL, discovered endpoints, Client ID, Client Secret, and optional Audience fields

Provider Configuration - enter your OIDC issuer URL and client credentials, then Discover endpoints to validate.

4. Discover claims

On the Attribute Mapping screen, click Discover Claims to fetch live claims from your IdP.

Bifrost opens a sign-in popup - no session is created. Once you authenticate, it returns the exact claims your IdP is sending in the JWT. Use this to confirm which attributes - groups, roles, department, or custom claims - are present before building your mappings.

Bifrost Discover Claims screen listing all claims returned by the generic OIDC provider

Discover Claims - shows all claims the IdP is returning in the JWT so you can reference exact names when building mappings.

> [!NOTE]
>
> If Discover Claims fails, confirm your IdP is configured to allow the openid, profile, and email scopes and that the discovery callback URI is registered.

5. Set up attribute mappings

Use the sections below the claim list to map IdP claim values to Bifrost roles, teams, and business units.

Attribute-to-Role Mappings
