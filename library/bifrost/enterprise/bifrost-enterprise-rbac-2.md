---
title: "Role-Based Access Control: Protected Resources (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/rbac.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Role-Based Access Control: Protected Resources (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-rbac-3.md
---

# Role-Based Access Control

> Source: https://docs.getbifrost.ai/enterprise/rbac.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Role-Based Access Control: Protected Resources (cont. 1).

## Protected Resources (cont. 1)

| Resource | Description |
| - | - |
| WarpSession | Warp sessions: chat and conversation history (View), and deleting your own conversations (Delete). The chat panel also reads the Warp configuration, so chat users need Warp View too. Chat users can switch between the models a Warp Update holder has exposed, and cannot add to them |
| BackgroundJobs | The background jobs list. View lists jobs and their progress; Update cancels a job. Only Admin holds it by default |

## Operations

Most resources support the standard CRUD operations. Some resources expose specialized operations for security-sensitive or non-CRUD workflows.

| Operation | Description |
| - | - |
| View | Read-only access to view the resource |
| Create | Ability to create new instances of the resource |
| Update | Ability to modify existing resources |
| Delete | Ability to remove resources |
| Download | Ability to download resources, such as audit logs |
| Reveal | Ability to reveal original values for reversible redactions in Bifrost logs |
| Create Standalone | On VirtualKeys only. Lets members create keys that are not governed by their access profile. Without it, a key they create is owned by them, governed by their [access profiles](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md), and locked. A user who holds no access profile still gets a key, with no profile governing it. Granted to every role that can create keys until you remove it |
| ViewAs | On Users only. Lets the holder open the dashboard read-only as another user. Only Admin holds it by default. See [View as User](by-subject/bifrost/enterprise/bifrost-enterprise-view-as-user.md) |
| Inference operations | Ability to invoke specific inference surfaces, such as chat completions, embeddings, images, audio, and moderations |

## Managing Permissions

To assign or modify permissions for a role:

1. Navigate to Governance → Roles & Permissions
2. Click the menu icon (•••) on the role you want to modify
3. Select Manage Permissions

Manage Permissions dialog showing resource-based permission assignment

The Manage Permissions dialog provides a two-panel interface:

Left Panel - Resources:

* Lists all available resources
* Shows the count of enabled permissions per resource (e.g., "4/4 permissions")
* Click a resource to view its permissions

Right Panel - Permissions:

* Displays available operations for the selected resource
* Toggle switches to enable/disable each permission
* Shows operation descriptions for clarity

### Assigning Permissions

1. Select a Resource from the left panel
2. Toggle the operations you want to enable for this role
3. Repeat for other resources as needed
4. Click Save Permissions to apply changes

The footer shows the total permissions count (e.g., "42 of 42 permissions selected") to help track the role's access level.

## Best Practices

### Role Design

* Start with System Roles - Use Admin, Developer, and Viewer as templates
* Follow Least Privilege - Only grant permissions that are necessary
* Document Role Purpose - Use clear descriptions to explain each role's intent
* Review Regularly - Audit role assignments quarterly

### Permission Strategies

For Development Teams:

```
Developer role + specific resource access based on team focus
- Frontend team: VirtualKeys (View), Logs (View), Observability (View)
- Backend team: ModelProvider (CRUD), Plugins (CRUD), Logs (View)
```

For Security/Compliance Teams:

```
Custom "Auditor" role with:
- AuditLogs (View)
- Logs (View)
- GuardrailsConfig (View)
- Users (View)
```

For Operations Teams:

```
Custom "Ops" role with:
- Cluster (CRUD)
- Observability (View)
- Logs (View)
- Settings (View, Update)
```
