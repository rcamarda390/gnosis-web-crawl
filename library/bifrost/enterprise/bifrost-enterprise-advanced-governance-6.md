---
title: "User Provisioning (OIDC + SCIM): Microsoft Entra ID"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/advanced-governance.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use User Provisioning (OIDC + SCIM): Microsoft Entra ID."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance-5.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance-7.md
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/advanced-governance.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use User Provisioning (OIDC + SCIM): Microsoft Entra ID.

## Microsoft Entra ID

| Field | JSON key | Required | env.\* supported | Notes |
| - | - | - | - | - |
| Tenant ID | tenantId | Yes | Yes | Azure tenant ID or "common" for multi-tenant |
| Client ID | clientId | Yes | Yes | Application (client) ID |
| Client Secret | clientSecret | Yes | Yes | Client secret for OAuth authentication |
| Cloud | cloud | No | Yes | "commercial" (default) \| "gcc-high" \| "dod" |
| Audience | audience | No | Yes | JWT audience override (default: clientId) |
| App ID URI | appIdUri | No | Yes | App ID URI for v1.0 tokens (e.g. api://{clientId}) |
| Team IDs field | teamIdsField | No | Yes | JWT claim for group IDs (default: "groups") |
| Role mappings | attributeRoleMappings | No | Plain only | Array of { attribute, value, role } objects |
| Team mappings | attributeTeamMappings | No | Plain only | Array of { attribute, value, team, attributeType, attributeValue } objects |
| Business unit mappings | attributeBusinessUnitMappings | No | Plain only | Array of { attribute, value, businessUnit, attributeType, attributeValue } objects |
| Access profile mappings | attributeAccessProfileMappings | No | Plain only | Array of { attribute, value, accessProfile } objects. One rule per profile; all matching rules apply. |
| Claim SCIM attributes | claimScimAttributes | No | Plain only | Map of claim name -> { attributeType, attributeValue } |

## Keycloak

| Field | JSON key | Required | env.\* supported | Notes |
| - | - | - | - | - |
| Server URL | serverUrl | Yes | Yes | Base URL, e.g. https://keycloak.company.com (no /realms/…) |
| Realm | realm | Yes | Yes | e.g. "master" or "my-app" |
| Client ID | clientId | Yes | Yes | Application client ID |
| Client Secret | clientSecret | No | Yes | For confidential clients |
| Audience | audience | No | Yes | JWT audience for token validation |
| Team IDs field | teamIdsField | No | Yes | JWT claim for group IDs (default: "groups") |
| Role mappings | attributeRoleMappings | No | Plain only | Array of { attribute, value, role } objects |
| Team mappings | attributeTeamMappings | No | Plain only | Array of { attribute, value, team, attributeType, attributeValue } objects |
| Business unit mappings | attributeBusinessUnitMappings | No | Plain only | Array of { attribute, value, businessUnit, attributeType, attributeValue } objects |
| Access profile mappings | attributeAccessProfileMappings | No | Plain only | Array of { attribute, value, accessProfile } objects. One rule per profile; all matching rules apply. |
| Claim SCIM attributes | claimScimAttributes | No | Plain only | Map of claim name -> { attributeType, attributeValue } |

## Zitadel

| Field | JSON key | Required | env.\* supported | Notes |
| - | - | - | - | - |
| Domain | domain | Yes | Yes | e.g. "my-instance.zitadel.cloud" or "auth.company.com" |
| Client ID | clientId | Yes | Yes | Application client ID |
| Client Secret | clientSecret | No | Yes | For confidential clients |
| Project ID | projectId | No | Yes | For project-scoped role claims |
| Audience | audience | No | Yes | Access-token audience override |
| Service account client ID | serviceAccountClientId | No | Yes | Service account for provisioning API access |
| Service account client secret | serviceAccountClientSecret | No | Yes | Service account secret |
| Team IDs field | teamIdsField | No | Yes | JWT claim for group IDs |
| Role mappings | attributeRoleMappings | No | Plain only | Array of { attribute, value, role } objects |
| Team mappings | attributeTeamMappings | No | Plain only | Array of { attribute, value, team, attributeType, attributeValue } objects |
| Business unit mappings | attributeBusinessUnitMappings | No | Plain only | Array of { attribute, value, businessUnit, attributeType, attributeValue } objects |
| Access profile mappings | attributeAccessProfileMappings | No | Plain only | Array of { attribute, value, accessProfile } objects. One rule per profile; all matching rules apply. |
| Claim SCIM attributes | claimScimAttributes | No | Plain only | Map of claim name -> { attributeType, attributeValue } |
