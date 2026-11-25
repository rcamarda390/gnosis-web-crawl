---
title: "Role-Based Access Control"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/rbac.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Role-Based Access Control."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-rbac-2.md
---

# Role-Based Access Control

> Source: https://docs.getbifrost.ai/enterprise/rbac.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Role-Based Access Control.

> Manage user access with fine-grained permissions across Bifrost resources using roles and permissions.

## Overview

Role-Based Access Control (RBAC) in Bifrost Enterprise provides fine-grained access management for your organization. RBAC allows you to define roles with specific permissions, controlling what users can view, create, update, or delete across all Bifrost resources.

Key Benefits:

* Principle of Least Privilege - Grant users only the permissions they need
* Centralized Access Management - Manage all permissions from a single interface
* Audit-Ready - Track who has access to what for compliance requirements
* Flexible Role Design - Use system roles or create custom roles for your organization

RBAC integrates seamlessly with [User Provisioning (OIDC)](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md), automatically assigning roles based on your IdP groups and claims.

## Roles & Permissions

Navigate to Governance → Roles & Permissions in the Bifrost dashboard to manage roles.

Roles & Permissions management interface showing system roles

### System Roles

Bifrost includes three pre-configured system roles that cover common access patterns:

| Role | Permissions | Description |
| - | - | - |
| Admin | 42 | Full access to all resources and operations |
| Developer | 27 | CRUD access to technical resources, view access to logs and cluster |
| Viewer | 14 | Read-only access to all resources |

System roles cannot be deleted, but their permissions can be customized to fit your organization's needs.

### Custom Roles

Create custom roles when system roles don't match your organizational structure. Custom roles are useful for:

* Specialized Teams - Create roles for QA, Security, or Compliance teams
* Project-Based Access - Limit access to specific resources per project
* Temporary Access - Grant limited permissions for contractors or auditors

To create a custom role:

1. Click Add Role in the top-right corner
2. Enter a Role Name (e.g., "Auditor", "QA Team")
3. Add a Description explaining the role's purpose
4. Click Create Role
5. Assign permissions using the Manage Permissions dialog

## Resources & Operations

RBAC permissions are defined as combinations of Resources and Operations.

## Protected Resources

Bifrost protects access to the following resources:

| Resource | Description |
| - | - |
| Logs | Request and response logs |
| ModelProvider | AI model provider configurations |
| Observability | Monitoring and metrics dashboards |
| Plugins | Plugin configurations and management |
| VirtualKeys | Virtual key management |
| UserProvisioning | User and group provisioning settings |
| Users | User account management |
| AuditLogs | Audit trail and compliance logs |
| GuardrailsConfig | Guardrail rules and configuration |
| GuardrailsProviders | Guardrail provider profiles |
| Cluster | Cluster configuration and nodes |
| Settings | Workspace settings |
| MCPGateway | MCP Gateway configurations |
| VirtualMCPs | Virtual MCP management (authorizes both /api/mcp/virtual-mcps and the deprecated /api/mcp/tool-groups) |
| MCPLogs | MCP tool execution logs |
| Relays | [Relay](https://docs.getbifrost.ai/relays/overview.md) configuration: endpoints, routes and pricing |
| RelayLogs | [Relay Logs](https://docs.getbifrost.ai/relays/overview.md#see-every-call): View reads relay calls, Delete removes them. Scoped by data access control independently of Logs |
| Routers | Routers: their classifiers, the model each tier gets, and the requests they take. View reads them; Create adds a router, resets one, retries its warmup, and classifies statements (a call to the router's model); Update edits a router and adds phrases; Delete removes one. Separate from Governance, which keeps the Complexity Router, and from RoutingRules |
| AdaptiveRouter | Adaptive routing: View reads the dashboard, incidents and settings; Update changes the settings and releases [held keys](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md) |
| Warp | Warp configuration and log index backfills. View reads the configuration; Update saves it, including which models Warp offers, and runs backfills |
