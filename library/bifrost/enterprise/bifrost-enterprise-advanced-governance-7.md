---
title: "User Provisioning (OIDC + SCIM): Google Workspace"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/advanced-governance.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use User Provisioning (OIDC + SCIM): Google Workspace."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance-6.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance-8.md
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/advanced-governance.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use User Provisioning (OIDC + SCIM): Google Workspace.

## Google Workspace

| Field | JSON key | Required | env.\* supported | Notes |
| - | - | - | - | - |
| Domain | domain | Yes | Yes | Google Workspace domain (e.g. "company.com") |
| Client ID | clientId | Yes | Yes | Google OAuth2 client ID |
| Client Secret | clientSecret | No | Yes | For token revocation |
| Credential mode | credentialMode | No | Yes | "inherit" (ADC) \| "env" \| "file" |
| Service account JSON | serviceAccountJson | No | Yes | Raw service account JSON string |
| Service account env var | serviceAccountEnvVar | No | Yes | Env var containing the service account JSON |
| Service account file | serviceAccountFile | No | Yes | Path to the service account JSON key file |
| Admin email | adminEmail | Conditional | Yes | Required for Directory API / domain-wide delegation |
| Impersonate service account | impersonateServiceAccount | No | Yes | GCP SA email to impersonate when using ADC + Workload Identity |
| Audience | audience | No | Yes | Optional JWT audience override |
| Team IDs field | teamIdsField | No | Yes | Claim field for group IDs (default: "groups") |
| Role mappings | attributeRoleMappings | No | Plain only | Array of { attribute, value, role } objects |
| Team mappings | attributeTeamMappings | No | Plain only | Array of { attribute, value, team, attributeType, attributeValue } objects |
| Business unit mappings | attributeBusinessUnitMappings | No | Plain only | Array of { attribute, value, businessUnit, attributeType, attributeValue } objects |
| Access profile mappings | attributeAccessProfileMappings | No | Plain only | Array of { attribute, value, accessProfile } objects. One rule per profile; all matching rules apply. |
| Claim SCIM attributes | claimScimAttributes | No | Plain only | Map of claim name -> { attributeType, attributeValue } |

## Configuring from the dashboard

1. Navigate to Governance → User Provisioning in the Bifrost dashboard.
2. Select your identity provider from the OIDC Provider dropdown.
3. Fill in the provider-specific fields. Required fields are marked and validated on Verify.

Selecting an OIDC provider in the Bifrost dashboard

4. Click Verify to test credentials end-to-end. Bifrost will reach the provider's JWKS / directory endpoint and report any failures.
5. Configure Attribute → Role / Team / Business Unit / Access Profile mappings as needed.
6. Toggle Enabled and click Save Configuration.

> [!WARNING]
>
> After enabling a new provider, the next dashboard load redirects to your IdP for login. Test in an incognito window first to avoid being locked out of your current session.

## Attribute mappings

Attribute mappings let you translate claim values into Bifrost roles, teams, or business units without forcing your IdP admins to restructure claim names.

Preview of users matching an import filter

Each mapping is an ordered rule:

```json theme={null}
{
  "attribute": "department",
  "value": "Engineering",
  "role": "developer"
}
```

How matches combine:

* Role mappings — a user holds exactly one role. By default the matching role with the most permissions wins, with ties going to the rule higher in the list; switch the role resolution setting to first matching role to make list order decide. A "value": "*" rule matches any value of the attribute, but only when the attribute is present; it is not a fallback for users without it. There is no default role: a sign-in that matches no role rule is refused.
* Team mappings, business unit mappings, access profile mappings, and project mappings — all matching rules apply, so a user with department=Platform and group=sre can be placed on multiple teams, business units, and access profiles at once.

Claim values can be strings, arrays, or nested objects — Bifrost resolves dotted paths (e.g., realm_access.roles).
