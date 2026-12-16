---
title: "User Provisioning (OIDC + SCIM): How it works"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/advanced-governance.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use User Provisioning (OIDC + SCIM): How it works."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance-3.md
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/advanced-governance.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use User Provisioning (OIDC + SCIM): How it works.

## How it works

OIDC authentication and provisioning flow

1. Login — Bifrost redirects unauthenticated users to the provider's authorization endpoint (Authorization Code flow).
2. Token exchange — on callback, Bifrost exchanges the code for an access token and refresh token, stores them in an HttpOnly cookie / server session, and validates the JWT against the provider's JWKS.
3. Identity extraction — configurable JWT claims (userIdField, rolesField, teamIdsField) are mapped to a Bifrost user, role, and teams. Provider-specific app roles or custom attributes override claim lookup.
4. Attribute mapping — optional attributeRoleMappings, attributeTeamMappings, attributeBusinessUnitMappings, attributeAccessProfileMappings, and attributeProjectMappings translate claim values (e.g., a department string or Okta group name) into Bifrost roles, teams, business units, access profiles, or projects. A sign-in that resolves to no role is refused; there is no default role.
5. Session refresh — when a dashboard session expires, Bifrost silently refreshes it with the IdP and re-applies the fresh claims. If the refresh fails and the IdP reports the user is no longer active, the user is removed.
6. Directory sync — when SCIM Provisioning is off and directory API credentials are configured, Bifrost re-reads users from the IdP every Directory sync interval (default 24 hours), updating and removing users.
7. Bulk import — admins can preview users matching a filter and bulk-import them via the dashboard, which calls the provider's user directory API. Unavailable while SCIM Provisioning is on.
8. SCIM push — IdPs configured with a SCIM provisioning connector can push user creates, updates, deactivations, and deletes to Bifrost in real time via /scim/v2.
9. Deprovisioning — a SCIM deactivation or DELETE, a failed session refresh for a user the IdP reports inactive, or directory sync no longer finding the user, removes the user locally. A refused sign-in never removes anyone.

## How it works (cont. 1)

For the full picture of what each channel changes, and how removals work, see [How identity sync works](by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works.md).
