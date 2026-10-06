---
title: "User Provisioning (OIDC + SCIM): Bulk user provisioning"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/user-provisioning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use User Provisioning (OIDC + SCIM): Bulk user provisioning."
relates_to: ["bifrost-enterprise-user-provisioning", "bifrost-enterprise-user-provisioning-9"]
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/user-provisioning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use User Provisioning (OIDC + SCIM): Bulk user provisioning.

## Bulk user provisioning

There are two ways to get users into Bifrost, depending on what your IdP supports:

**Via API token (bulk import):**

Providers that support a directory API (Okta, Entra, Keycloak, Zitadel, Google Workspace) allow you to preview and import users in bulk from the dashboard:

1. Go to **Governance → User Provisioning → Import Users**.
2. Select a filter — groups, roles, departments, or a custom query depending on provider support.
3. Click **Preview** to see up to 50 matching users.
4. Click **Import** to create them in Bifrost with role / team / BU assignments applied.

<Frame>
  <img src="https://mintcdn.com/bifrost/DI7XIVV33XNLaXJJ/media/user-provisioning/scim-import-preview.png?fit=max&auto=format&n=DI7XIVV33XNLaXJJ&q=85&s=2d108b02300630769e46a490775a5b12" alt="Preview of users matching an import filter" width="3472" height="2252" data-path="media/user-provisioning/scim-import-preview.png" />
</Frame>

Re-running an import reconciles existing users — role and team changes in the IdP are reflected on the next import.

**Via SCIM push (real-time):**

If the IdP supports SCIM provisioning (e.g. Okta with a SCIM app), you can configure it to push users to Bifrost automatically — no manual import needed. Users are created, updated, and deactivated in Bifrost as they change in the IdP. See the [Inbound SCIM 2.0 provisioning](#inbound-scim-20-provisioning) section and your IdP's setup guide for configuration steps.

***

## Troubleshooting

| Symptom | Likely cause |
| - | - |
| Access denied: no application role or group mapping is assigned to this user. | Make sure you have assigned the user to the Bifrost IdP application and they have a valid group/attribute mapping to a role in Bifrost. |
| Redirect loop on login | Make sure you have restarted pods/Bifrost instance after changing OIDC configuration, or check for a redirect URI mismatch. Exact string match required — check trailing slashes and `http` vs `https`. |
| `invalid audience` | `audience` field does not match the access token's `aud` claim. Use the same value your IdP issues. |
| Empty roles / teams | Claim mapping is off. Verify the JWT at [jwt.io](https://jwt.io) and check `rolesField` / `teamIdsField`. |
| Token refresh failing | `offline_access` scope missing or refresh token revoked. Re-enable the scope and re-authenticate. |
| First user gets Admin | By design — if no matching role mapping applies, the first user is promoted to Admin so they can finish configuration. Subsequent users default to Viewer. |
| SCIM `401 Unauthorized` | The `Authorization: Bearer <token>` header is missing or the provisioning token has been rotated. Rotate a new token and update your IdP SCIM connector. |
| SCIM writes not updating teams / roles | Ensure `attributeTeamMappings` / `attributeRoleMappings` reference the correct attribute name (e.g. `department`, not `Department`). Attribute matching is case-insensitive for values but the attribute key must match exactly. |
| SCIM group push not placing users in teams | Make sure `claimScimAttributes` sets `"attributeType": "group"` for the claim your `attributeTeamMappings` rules reference. Without this, group `displayName` is not evaluated against team mappings. |

Provider-specific troubleshooting lives in each IdP's guide.

***

## Related

* [Role-Based Access Control](./rbac) — permissions model and custom roles
* [Advanced Governance](./advanced-governance) — budgets, limits, and compliance
* [Audit Logs](./audit-logs) — track authentication events and role changes

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
