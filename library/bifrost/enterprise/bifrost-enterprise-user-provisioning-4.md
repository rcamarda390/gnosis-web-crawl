---
title: "User Provisioning (OIDC + SCIM): Configuration reference (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/user-provisioning.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use User Provisioning (OIDC + SCIM): Configuration reference (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning-3.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning-5.md
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/user-provisioning.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User Provisioning (OIDC + SCIM): Configuration reference (cont. 1).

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
| claimScimAttributes | Optional | Map of claim name -> { attributeType, attributeValue }, defining per-claim SCIM interpretation. See claimScimAttributes. |

## Configuration reference (cont. 2)

Provider-specific fields (domain, tenant ID, server URL, service-account credentials) are documented in each IdP's setup guide.

> [!NOTE]
>
> Changing scim_config at runtime through the UI is applied after saving. For file-based configuration, restart the Bifrost server to pick up changes.

## Environment variable support

Fields marked env.\* supported accept "env.VAR_NAME" in addition to a literal value — Bifrost resolves the variable from the process environment at startup. Attribute mapping arrays are always plain JSON (they cannot reference env vars).

## Okta

| Field | JSON key | Required | env.\* supported | Notes |
| - | - | - | - | - |
| Issuer URL | issuerUrl | Yes | Yes | Org server: https://domain.okta.com; Custom: …/oauth2/default |
| Client ID | clientId | Yes | Yes | Application Client ID |
| Client Secret | clientSecret | No | Yes | Required for token revocation |
| API Token | apiToken | No | Yes | Required for bulk user sync, team sync, and 24-hour Okta background reconciliation |
| Audience | audience | No | Yes | Only applies to Custom Authorization Server |
| Team IDs field | teamIdsField | No | Yes | JWT claim for group IDs (default: "groups") |
| Role mappings | attributeRoleMappings | No | Plain only | Array of { attribute, value, role } objects |
| Team mappings | attributeTeamMappings | No | Plain only | Array of { attribute, value, team, attributeType, attributeValue } objects |
| Business unit mappings | attributeBusinessUnitMappings | No | Plain only | Array of { attribute, value, businessUnit, attributeType, attributeValue } objects |
| Access profile mappings | attributeAccessProfileMappings | No | Plain only | Array of { attribute, value, accessProfile } objects. One rule per profile; all matching rules apply. |
| Claim SCIM attributes | claimScimAttributes | No | Plain only | Map of claim name -> { attributeType, attributeValue } |
