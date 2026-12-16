---
title: "User Provisioning (OIDC + SCIM): Configuration reference"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/advanced-governance.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use User Provisioning (OIDC + SCIM): Configuration reference."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance-3.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance-5.md
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/advanced-governance.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use User Provisioning (OIDC + SCIM): Configuration reference.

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

## Configuration reference (cont. 1)

| Field | Required | Description |
| - | - | - |
| clientId | Yes | OAuth client ID from the identity provider. |
| clientSecret | Usually | Client secret. Required for confidential clients and (where applicable) token revocation. |
| audience | Optional | JWT audience to validate against. Defaults vary per provider. |
| attributeRoleMappings | Optional | List of { attribute, value, role } rules. A user gets one role; roleResolutionStrategy picks it when several rules match. |
| roleResolutionStrategy | Optional | highestPermissionCount (default): the matching role with the most permissions, ties by list order. order: the first matching rule. |
| attributeTeamMappings | Optional | List of { attribute, value, team } rules (all matches apply). |
| attributeBusinessUnitMappings | Optional | List of { attribute, value, businessUnit } rules (all matches apply). |
| attributeAccessProfileMappings | Optional | List of { attribute, value, accessProfile } rules (all matches apply). The user holds every profile they match, in addition to those from their role and any assigned by hand. |
| attributeProjectMappings | Optional | List of { attribute, value, project } rules (all matches apply). |
| claimsSyncMode | Optional | Only used when SCIM Provisioning is on. both (default): sign-in claims and SCIM both update users. scim: SCIM alone; sign-in claims are ignored and new users must be pushed over SCIM. See [Choosing a sync mode](by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works.md). |
| bulkSyncInterval | Optional | How often directory sync runs, e.g. 12h or 7d (default 24h, from 1h to 30d). Not used when SCIM Provisioning is on or without directory API credentials. |
| minSessionDuration | Optional | Shortest lifetime of a sign-in session before Bifrost re-checks it with the IdP, e.g. 30m, 8h or 1d (default 30m, from 5m to 7d). A session lasts the longer of this and the IdP token's lifetime. Applies with SCIM Provisioning on or off. |

## Configuration reference (cont. 2)

| Field | Required | Description |
| - | - | - |
| claimScimAttributes | Optional | Map of claim name -> { attributeType, attributeValue }, defining per-claim SCIM interpretation. See claimScimAttributes. |

Provider-specific fields (domain, tenant ID, server URL, service-account credentials) are documented in each IdP's setup guide.

> [!NOTE]
>
> Changing scim_config at runtime through the UI is applied after saving. For file-based configuration, restart the Bifrost server to pick up changes.
