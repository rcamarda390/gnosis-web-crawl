---
title: "SSO using OIDC: Optional Next Steps"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-keycloak/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC: Optional Next Steps."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-keycloak-oidc.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-keycloak-oidc-3.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-keycloak/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC: Optional Next Steps.

## Optional Next Steps

Import users from Keycloak - once SSO is configured, you can bulk-import users from Keycloak into Bifrost without waiting for each user to log in. Go to Governance → Users → Sync Users from Keycloak and filter by group or realm role to preview and import matching users.

Sync Users from IdP dialog showing Filter by Groups with Engineering, Operations, and Platform checkboxes, and Filter by Roles section

Sync Users from Keycloak - filter by group membership or realm role to select which users to import into Bifrost.

Imported users appear in Governance → Users with their role and team assignments applied immediately.

Bifrost Users page showing a user with Admin role and Engineering and Platform teams, marked Managed by Keycloak

Users page after syncing - users are marked Managed by Keycloak and receive their roles and teams from the attribute mappings.

## Troubleshooting

serverUrl must not include /realms/{realm} - the Server URL field takes the base Keycloak URL only. Set the realm separately in the Realm field. Example: https://keycloak.company.com + Realm Bifrost - not https://keycloak.company.com/realms/Bifrost.

Users are redirected back to login - confirm the client's Valid redirect URIs exactly match your Bifrost login URL (trailing slash matters). Verify the client is Enabled in Keycloak.

Roles not appearing in the token - check that the User Realm Role mapper adds to both ID and access tokens. Use Evaluate on the client scope in Keycloak to preview the token a specific user would receive.

Groups not appearing in the token - verify the Group Membership mapper has Full group path enabled and is added to ID token, access token, and userinfo.

jwks keys not found - confirm the Server URL is reachable from Bifrost. The JWKS endpoint is {serverUrl}/realms/{realm}/protocol/openid-connect/certs.
