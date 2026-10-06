---
title: "Role-Based Access Control"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/rbac.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Role-Based Access Control."
relates_to: ["bifrost-enterprise-rbac-2"]
---

# Role-Based Access Control

> Source: https://docs.getbifrost.ai/enterprise/rbac.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Role-Based Access Control.

> Manage user access with fine-grained permissions across Bifrost resources using roles and permissions.

## Overview

Role-Based Access Control (RBAC) in Bifrost Enterprise provides fine-grained access management for your organization. RBAC allows you to define roles with specific permissions, controlling what users can view, create, update, or delete across all Bifrost resources.

**Key Benefits:**

* **Principle of Least Privilege** - Grant users only the permissions they need
* **Centralized Access Management** - Manage all permissions from a single interface
* **Audit-Ready** - Track who has access to what for compliance requirements
* **Flexible Role Design** - Use system roles or create custom roles for your organization

RBAC integrates seamlessly with [User Provisioning (OIDC)](./user-provisioning), automatically assigning roles based on your IdP groups and claims.

***

## Roles & Permissions

Navigate to **Governance** → **Roles & Permissions** in the Bifrost dashboard to manage roles.

<Frame>
  <img src="https://mintcdn.com/bifrost/YVPOKLjzRQBF-BaY/media/rbac/rbac-list.png?fit=max&auto=format&n=YVPOKLjzRQBF-BaY&q=85&s=71a3815ef0024cea85fc7b7a77e50aef" alt="Roles & Permissions management interface showing system roles" width="3504" height="2120" data-path="media/rbac/rbac-list.png" />
</Frame>

### System Roles

Bifrost includes three pre-configured system roles that cover common access patterns:

| Role | Permissions | Description |
| - | - | - |
| **Admin** | 42 | Full access to all resources and operations |
| **Developer** | 27 | CRUD access to technical resources, view access to logs and cluster |
| **Viewer** | 14 | Read-only access to all resources |

System roles cannot be deleted, but their permissions can be customized to fit your organization's needs.

### Custom Roles

Create custom roles when system roles don't match your organizational structure. Custom roles are useful for:

* **Specialized Teams** - Create roles for QA, Security, or Compliance teams
* **Project-Based Access** - Limit access to specific resources per project
* **Temporary Access** - Grant limited permissions for contractors or auditors

**To create a custom role:**

1. Click **Add Role** in the top-right corner
2. Enter a **Role Name** (e.g., "Auditor", "QA Team")
3. Add a **Description** explaining the role's purpose
4. Click **Create Role**
5. Assign permissions using the Manage Permissions dialog

***
