---
title: "User Provisioning (OIDC + SCIM): Capabilities"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/user-provisioning.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use User Provisioning (OIDC + SCIM): Capabilities."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning-4.md
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/user-provisioning.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User Provisioning (OIDC + SCIM): Capabilities.

## Capabilities

| Capability | Description |
| - | - |
| OAuth 2.0 / OIDC SSO | Authorization Code + PKCE with configurable scopes (openid profile email offline_access). |
| JWKS validation | JWTs are validated against the provider's published JWKS keys; configuration is cached and auto-refreshed. |
| Role mapping | Map from a claim value (string or array) to Admin / Developer / Viewer or a custom role. When several match, the role with the most permissions wins by default, or the first matching rule if you choose list order. |
| Team mapping | Map multiple claim values to Bifrost teams in a single pass (a user can belong to many teams). |
| Business unit mapping | Map claim values to Bifrost business units. All matching rules apply, and a user can belong to many. |
| Access profile mapping | Map claim values to [access profiles](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md). All matching rules apply, and the user holds every profile they match. |
| Provisioning preview | Preview up to 50 users matching filters (groups, roles, departments) before importing. |
| Bulk import | Import matched users into Bifrost with role + team + BU assignments applied. |
| Team sync | Sync IdP groups as Bifrost teams with a single action. |
| Business unit sync | Sync IdP organizational units as Bifrost business units. |
| Inbound SCIM 2.0 | IdPs push user and group changes to Bifrost via /scim/v2 in real time. Bearer-token authenticated. |
| SCIM attribute mapping | SCIM user attributes (including enterprise extension fields) drive role, team, business unit, and access profile assignments automatically on every SCIM write. |
| Project mapping | Map claim values to [projects](by-subject/bifrost/enterprise/bifrost-enterprise-projects.md). |
| Deprovisioning | SCIM DELETE and deactivation (active: false) are handled immediately. With SCIM off, Bifrost also removes users whose session refresh fails because the IdP reports them inactive, and users directory sync finds disabled, unassigned, or missing. |

## Capabilities (cont. 1)

| Capability | Description |
| - | - |
| API key pass-through | Requests using Bifrost API keys (bfst-*) bypass OIDC user-provisioning middleware so inference traffic is not affected. |

## Background lifecycle reconciliation

Bifrost's lifecycle model combines session refresh, background directory sync, and real-time SCIM push.

* Session refresh - When a user's session expires, Bifrost refreshes it with the IdP and re-applies the fresh claims. If a refresh fails and the IdP reports the user inactive, Bifrost removes the user.
* Directory sync - With directory API credentials configured, Bifrost re-reads users from the IdP every Directory sync interval (bulkSyncInterval, default 24h, from 1h to 30d). It updates mapped roles, teams, business units, access profiles, and projects, and removes users that are disabled, unassigned, or no longer listed.
* SCIM push - When SCIM Provisioning is on, your IdP pushes every change, including deactivations and deletes, in real time.

## Configuration reference

All providers share the same outer config shape in config.json:

```json theme={null}
{
  "scim_config": {
    "enabled": true,
    "provider": "okta | entra | zitadel | keycloak | google | auth0 | generic | sailpoint",
    "config": {
      "...": "provider-specific fields - see each IdP guide"
    },
    "trusted_networks": [{ "cidr": "10.20.0.0/16", "description": "On-prem Keycloak" }]
  }
}
```

trusted_networks is the private IP/CIDR allowlist the SSRF guard consults before outbound discovery calls, so a self-hosted IdP on an internal network is reachable - see [Generic OIDC](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-generic-oidc-oidc.md) for when you need it. Entries are { cidr, description }; a bare IP is a single host and hostnames are rejected. Declaring the key makes config.json own the whole list (an explicit [] clears ranges added from the dashboard); omit it to leave them untouched.

Shared fields across providers:
