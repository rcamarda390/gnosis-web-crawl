---
title: "Role-Based Access Control: Integration with Identity Providers"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/rbac.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Role-Based Access Control: Integration with Identity Providers."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-rbac-2.md
---

# Role-Based Access Control

> Source: https://docs.getbifrost.ai/enterprise/rbac.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Role-Based Access Control: Integration with Identity Providers.

## Integration with Identity Providers

When using [User Provisioning](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md) with Okta, Entra, Zitadel, Keycloak, Google Workspace, Auth0, SailPoint, or a generic OIDC provider, roles can be assigned automatically from:

* IdP Groups - Map identity provider groups to Bifrost roles
* App Roles - Sync application roles from your IdP
* Claims - Use custom claims to determine role assignment

A user's role is re-checked at every sign-in, session refresh, and SCIM push, so a role change in your IdP reaches Bifrost without any manual step. A role value that matches one of your attribute mappings for roles replaces the user's current role. A role attribute whose value matches no mapping removes the role, and the sign-in is refused. If neither the token nor what Bifrost remembers from earlier sign-ins has any attribute your role mappings read, Bifrost treats it as a misconfiguration: the sign-in is refused with a 403, and the user's role and data are kept as they are. In SCIM only mode, sign-in ignores the token: the role comes from what SCIM last sent, and a user whose SCIM data resolves no role is refused. There is no default role. See [How roles are decided](by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works.md).

What each role can see is set separately with its [data access scope](by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md).

## API Access

Roles and permissions can also be managed via the API:

List all roles:

```bash theme={null}
curl -X GET http://localhost:8080/api/roles \
  -H "Authorization: Bearer <admin_token>"
```

Get role permissions:

```bash theme={null}
curl -X GET http://localhost:8080/api/roles/{role_id}/permissions \
  -H "Authorization: Bearer <admin_token>"
```

Update role permissions:

```bash theme={null}
curl -X PUT http://localhost:8080/api/roles/{role_id}/permissions \
  -H "Authorization: Bearer <admin_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "permission_ids": [1, 2, 3, 4, 5]
  }'
```

Create a custom role:

```bash theme={null}
curl -X POST http://localhost:8080/api/roles \
  -H "Authorization: Bearer <admin_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Auditor",
    "description": "Read-only access for compliance auditing"
  }'
```

## Next Steps

* [Data Access Control](by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md) - Decide which records each role can see
* [Access Profiles](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md) - Attach provider, model, and budget policies to roles
* [Setting up Okta](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-oidc.md) - Configure Okta for SSO with role sync
* [Setting up Microsoft Entra](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-oidc.md) - Configure Entra ID for SSO with role sync
* [Audit Logs](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md) - Track permission usage and access patterns
