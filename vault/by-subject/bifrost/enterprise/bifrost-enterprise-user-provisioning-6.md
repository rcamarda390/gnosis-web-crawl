---
title: "User Provisioning (OIDC + SCIM): Zitadel"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/user-provisioning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use User Provisioning (OIDC + SCIM): Zitadel."
relates_to: ["bifrost-enterprise-user-provisioning", "bifrost-enterprise-user-provisioning-5", "bifrost-enterprise-user-provisioning-7"]
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/user-provisioning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use User Provisioning (OIDC + SCIM): Zitadel.

## Zitadel

| Field | JSON key | Required | env.\* supported | Notes |
| - | - | - | - | - |
| Domain | `domain` | Yes | Yes | e.g. `"my-instance.zitadel.cloud"` or `"auth.company.com"` |
| Client ID | `clientId` | Yes | Yes | Application client ID |
| Client Secret | `clientSecret` | No | Yes | For confidential clients |
| Project ID | `projectId` | No | Yes | For project-scoped role claims |
| Audience | `audience` | No | Yes | Access-token audience override |
| Service account client ID | `serviceAccountClientId` | No | Yes | Service account for provisioning API access |
| Service account client secret | `serviceAccountClientSecret` | No | Yes | Service account secret |
| Team IDs field | `teamIdsField` | No | Yes | JWT claim for group IDs |
| Role mappings | `attributeRoleMappings` | No | **Plain only** | Array of `{ attribute, value, role }` objects |
| Team mappings | `attributeTeamMappings` | No | **Plain only** | Array of `{ attribute, value, team, attributeType, attributeValue }` objects |
| Business unit mappings | `attributeBusinessUnitMappings` | No | **Plain only** | Array of `{ attribute, value, businessUnit, attributeType, attributeValue }` objects |
| Access profile mappings | `attributeAccessProfileMappings` | No | **Plain only** | Array of `{ attribute, value, accessProfile }` objects. One rule per profile; all matching rules apply. |
| Claim SCIM attributes | `claimScimAttributes` | No | **Plain only** | Map of claim name -> `{ attributeType, attributeValue }` |

## Google Workspace

| Field | JSON key | Required | env.\* supported | Notes |
| - | - | - | - | - |
| Domain | `domain` | Yes | Yes | Google Workspace domain (e.g. `"company.com"`) |
| Client ID | `clientId` | Yes | Yes | Google OAuth2 client ID |
| Client Secret | `clientSecret` | No | Yes | For token revocation |
| Credential mode | `credentialMode` | No | Yes | `"inherit"` (ADC) \| `"env"` \| `"file"` |
| Service account JSON | `serviceAccountJson` | No | Yes | Raw service account JSON string |
| Service account env var | `serviceAccountEnvVar` | No | Yes | Env var containing the service account JSON |
| Service account file | `serviceAccountFile` | No | Yes | Path to the service account JSON key file |
| Admin email | `adminEmail` | Conditional | Yes | Required for Directory API / domain-wide delegation |
| Impersonate service account | `impersonateServiceAccount` | No | Yes | GCP SA email to impersonate when using ADC + Workload Identity |
| Audience | `audience` | No | Yes | Optional JWT audience override |
| Team IDs field | `teamIdsField` | No | Yes | Claim field for group IDs (default: `"groups"`) |
| Role mappings | `attributeRoleMappings` | No | **Plain only** | Array of `{ attribute, value, role }` objects |
| Team mappings | `attributeTeamMappings` | No | **Plain only** | Array of `{ attribute, value, team, attributeType, attributeValue }` objects |
| Business unit mappings | `attributeBusinessUnitMappings` | No | **Plain only** | Array of `{ attribute, value, businessUnit, attributeType, attributeValue }` objects |
| Access profile mappings | `attributeAccessProfileMappings` | No | **Plain only** | Array of `{ attribute, value, accessProfile }` objects. One rule per profile; all matching rules apply. |
| Claim SCIM attributes | `claimScimAttributes` | No | **Plain only** | Map of claim name -> `{ attributeType, attributeValue }` |
