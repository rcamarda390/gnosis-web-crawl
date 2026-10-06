---
title: "Role-Based Access Control: Integration with Identity Providers"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/rbac.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Role-Based Access Control: Integration with Identity Providers."
relates_to: ["bifrost-enterprise-rbac", "bifrost-enterprise-rbac-2"]
---

# Role-Based Access Control

> Source: https://docs.getbifrost.ai/enterprise/rbac.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Role-Based Access Control: Integration with Identity Providers.

## Integration with Identity Providers

When using [User Provisioning (OIDC)](./user-provisioning) with Okta, Entra, Zitadel, Keycloak, or Google Workspace, roles can be automatically assigned based on:

* **IdP Groups** - Map identity provider groups to Bifrost roles
* **App Roles** - Sync application roles from your IdP
* **Claims** - Use custom claims to determine role assignment

Users authenticated via SSO receive their role assignments automatically on first login, with permissions synchronized on each session.

***

## API Access

Roles and permissions can also be managed via the API:

**List all roles:**

```bash theme={null}
curl -X GET http://localhost:8080/api/roles \
  -H "Authorization: Bearer <admin_token>"
```

**Get role permissions:**

```bash theme={null}
curl -X GET http://localhost:8080/api/roles/{role_id}/permissions \
  -H "Authorization: Bearer <admin_token>"
```

**Update role permissions:**

```bash theme={null}
curl -X PUT http://localhost:8080/api/roles/{role_id}/permissions \
  -H "Authorization: Bearer <admin_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "permission_ids": [1, 2, 3, 4, 5]
  }'
```

**Create a custom role:**

```bash theme={null}
curl -X POST http://localhost:8080/api/roles \
  -H "Authorization: Bearer <admin_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Auditor",
    "description": "Read-only access for compliance auditing"
  }'
```

***

## Next Steps

* **[Setting up Okta](./setting-up-okta)** - Configure Okta for SSO with role sync
* **[Setting up Microsoft Entra](./setting-up-entra)** - Configure Entra ID for SSO with role sync
* **[Audit Logs](./audit-logs)** - Track permission usage and access patterns
* **[Advanced Governance](./advanced-governance)** - Learn about the complete governance framework

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
