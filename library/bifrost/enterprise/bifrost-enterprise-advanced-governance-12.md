---
title: "User Provisioning (OIDC + SCIM): Troubleshooting"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/advanced-governance.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use User Provisioning (OIDC + SCIM): Troubleshooting."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance-11.md
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/advanced-governance.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use User Provisioning (OIDC + SCIM): Troubleshooting.

## Troubleshooting

| Symptom | Likely cause |
| - | - |
| Access denied: no application role or group mapping is assigned to this user. | Make sure you have assigned the user to the Bifrost IdP application and they have a valid group/attribute mapping to a role in Bifrost. |
| Redirect loop on login | Make sure you have restarted pods/Bifrost instance after changing OIDC configuration, or check for a redirect URI mismatch. Exact string match required — check trailing slashes and http vs https. |
| invalid audience | audience field does not match the access token's aud claim. Use the same value your IdP issues. |
| Empty roles / teams | Claim mapping is off. Verify the JWT at [jwt.io](https://jwt.io) and check rolesField / teamIdsField. |
| Token refresh failing | offline_access scope missing or refresh token revoked. Re-enable the scope and re-authenticate. |
| Can't sign in as the first admin | There is no default role, not even for the first user. Map an IdP group or attribute to the Admin role before signing in. |
| "Provisioning is managed by SCIM" | The sync mode is SCIM only and your IdP hasn't pushed this user yet. Assign them to the Bifrost app in your IdP. |
| SCIM 401 Unauthorized | The Authorization: Bearer <token> header is missing or the provisioning token has been rotated. Rotate a new token and update your IdP SCIM connector. |
| SCIM writes not updating teams / roles | Ensure attributeTeamMappings / attributeRoleMappings reference the correct attribute name. SCIM attribute names and values are matched without regard to case; JWT claim names used at sign-in must match exactly. |
| SCIM group push not placing users in teams | Make sure claimScimAttributes sets "attributeType": "group" for the claim your attributeTeamMappings rules reference. Without this, group displayName is not evaluated against team mappings. |

Provider-specific troubleshooting lives in each IdP's guide.

## Related

* [Role-Based Access Control](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md) — permissions model and custom roles
* [How identity sync works](by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works.md) — what each sync changes, and how removals work
* [Access Profiles](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md) — what users get from their profiles
* [Audit Logs](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md) — track authentication events and role changes
