---
title: "Data Access Control (DAC): Fail-closed defaults"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/data-access-control.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Data Access Control (DAC): Fail-closed defaults."
relates_to: ["bifrost-enterprise-data-access-control"]
---

# Data Access Control (DAC)

> Source: https://docs.getbifrost.ai/enterprise/data-access-control.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Data Access Control (DAC): Fail-closed defaults.

## Fail-closed defaults

* Invalid scope values are rejected at the API.
* A user with no resolved team list under `team-data` sees an empty result set rather than falling back to all data.
* Rows that pre-date DAC adoption (no ownership stamp) remain visible under every scope. This is intentional for safe rollouts; newly created rows always carry ownership.
* Background jobs and migration runners have no user identity attached. They run unscoped because there is no principal to filter by.

***

## Configuring scope on a role (Web UI)

1. Navigate to **Workspace** -> **Governance & Access Control** -> **Roles**.
2. In the context menu, click **Set data visibility**.

<Frame>
  <img src="https://mintcdn.com/bifrost/QLFHHuNxpXu9WNnT/media/dac/dac-set-visibility.png?fit=max&auto=format&n=QLFHHuNxpXu9WNnT&q=85&s=f61c223a1bb282b1152c4858f3e065e9" alt="Create New Role dialog showing name, description, and data visibility fields" width="2664" height="1224" data-path="media/dac/dac-set-visibility.png" />
</Frame>

The **Roles** table includes a **Data Access** column showing the current scope of every role at a glance:

For programmatic configuration (create role, update scope, assign role to user, manage permissions), see the **RBAC** endpoints in the [API Reference](/api-reference).

***

## Behavior matrix

The table below summarizes which rows a member sees under each scope. Resources not listed here are not row-scoped.

| Resource | `own-data` | `team-data` | `all-data` |
| - | - | - | - |
| Virtual keys | Keys the user personally owns | Own keys + keys created by team members + keys attached to user's teams | All keys |
| Prompts | Prompts authored by the user (+ legacy unowned prompts) | Own prompts + prompts belonging to user's teams | All prompts |
| Teams | Teams the user belongs to or created | Same as own + teams created by team members | All teams |
| Customers | Customers derived from user's team or virtual key linkage | Same + customers created by team members | All customers |
| Routing rules | Rules user created | Rules created by user or any team member | All rules |
| Access profile attachments | Attachments matching user's role | Attachments held by user + team members | All attachments |
| Projects | Projects the user created or belongs to, showing only their own membership and shares | Same + projects created by or holding team members, with the roster limited to team members | All projects |
| Guardrails / Audit logs / Business units / MCP clients / Virtual MCPs | Rows the user created | Rows created by user + team members | All rows |

<Note>
  Rows created before DAC was adopted remain visible under every scope. New rows always carry
  ownership, so this fallback shrinks naturally as old data is replaced.
</Note>

***

## Next steps

* **[RBAC](/enterprise/rbac)** - Define the permissions whose results the data access scope filters.
* **[Access Profiles](/enterprise/access-profiles)** - Apply provider, model, and budget policies on top of scoped roles.
* **[User Provisioning](/enterprise/user-provisioning)** - Use OIDC to populate the roles and team memberships that DAC depends on.
* **[Audit Logs](/enterprise/audit-logs)** - Audit entries are scoped the same way, so each operator only sees logs for resources they can see.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
