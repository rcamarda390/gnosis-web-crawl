---
title: "Role-Based Access Control: Resources & Operations"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/rbac.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Role-Based Access Control: Resources & Operations."
relates_to: ["bifrost-enterprise-rbac", "bifrost-enterprise-rbac-3"]
---

# Role-Based Access Control

> Source: https://docs.getbifrost.ai/enterprise/rbac.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Role-Based Access Control: Resources & Operations.

## Resources & Operations

RBAC permissions are defined as combinations of **Resources** and **Operations**.

### Protected Resources

Bifrost protects access to the following resources:

| Resource | Description |
| - | - |
| **Logs** | Request and response logs |
| **ModelProvider** | AI model provider configurations |
| **Observability** | Monitoring and metrics dashboards |
| **Plugins** | Plugin configurations and management |
| **VirtualKeys** | Virtual key management |
| **UserProvisioning** | User and group provisioning settings |
| **Users** | User account management |
| **AuditLogs** | Audit trail and compliance logs |
| **GuardrailsConfig** | Guardrail rules and configuration |
| **GuardrailsProviders** | Guardrail provider profiles |
| **Cluster** | Cluster configuration and nodes |
| **Settings** | Workspace settings |
| **MCPGateway** | MCP Gateway configurations |
| **VirtualMCPs** | Virtual MCP management (authorizes both `/api/mcp/virtual-mcps` and the deprecated `/api/mcp/tool-groups`) |
| **MCPLogs** | MCP tool execution logs |
| **AdaptiveRouter** | Adaptive routing settings |

### Operations

Most resources support the standard CRUD operations. Some resources expose specialized operations for security-sensitive or non-CRUD workflows.

| Operation | Description |
| - | - |
| **View** | Read-only access to view the resource |
| **Create** | Ability to create new instances of the resource |
| **Update** | Ability to modify existing resources |
| **Delete** | Ability to remove resources |
| **Download** | Ability to download resources, such as audit logs |
| **Reveal** | Ability to reveal original values for reversible redactions in Bifrost logs |
| **Inference operations** | Ability to invoke specific inference surfaces, such as chat completions, embeddings, images, audio, and moderations |

***

## Managing Permissions

To assign or modify permissions for a role:

1. Navigate to **Governance** → **Roles & Permissions**
2. Click the **menu icon** (•••) on the role you want to modify
3. Select **Manage Permissions**

<Frame>
  <img src="https://mintcdn.com/bifrost/YVPOKLjzRQBF-BaY/media/rbac/rbac-edit-role.png?fit=max&auto=format&n=YVPOKLjzRQBF-BaY&q=85&s=0963a9d03f605399dd8c9fa84195ab5e" alt="Manage Permissions dialog showing resource-based permission assignment" width="3504" height="2126" data-path="media/rbac/rbac-edit-role.png" />
</Frame>

The Manage Permissions dialog provides a two-panel interface:

**Left Panel - Resources:**

* Lists all available resources
* Shows the count of enabled permissions per resource (e.g., "4/4 permissions")
* Click a resource to view its permissions

**Right Panel - Permissions:**

* Displays available operations for the selected resource
* Toggle switches to enable/disable each permission
* Shows operation descriptions for clarity

### Assigning Permissions

1. Select a **Resource** from the left panel
2. Toggle the **operations** you want to enable for this role
3. Repeat for other resources as needed
4. Click **Save Permissions** to apply changes

The footer shows the total permissions count (e.g., "42 of 42 permissions selected") to help track the role's access level.

***

## Best Practices

### Role Design

* **Start with System Roles** - Use Admin, Developer, and Viewer as templates
* **Follow Least Privilege** - Only grant permissions that are necessary
* **Document Role Purpose** - Use clear descriptions to explain each role's intent
* **Review Regularly** - Audit role assignments quarterly

### Permission Strategies

**For Development Teams:**

```
Developer role + specific resource access based on team focus
- Frontend team: VirtualKeys (View), Logs (View), Observability (View)
- Backend team: ModelProvider (CRUD), Plugins (CRUD), Logs (View)
```

**For Security/Compliance Teams:**

```
Custom "Auditor" role with:
- AuditLogs (View)
- Logs (View)
- GuardrailsConfig (View)
- Users (View)
```

**For Operations Teams:**

```
Custom "Ops" role with:
- Cluster (CRUD)
- Observability (View)
- Logs (View)
- Settings (View, Update)
```

***
