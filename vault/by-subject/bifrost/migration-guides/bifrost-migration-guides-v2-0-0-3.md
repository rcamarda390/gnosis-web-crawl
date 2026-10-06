---
title: "Migrating to v2.0.0: Endpoint mapping"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v2.0.0.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating to v2.0.0: Endpoint mapping."
relates_to: ["bifrost-migration-guides-v2-0-0", "bifrost-migration-guides-v2-0-0-2", "bifrost-migration-guides-v2-0-0-4"]
---

# Migrating to v2.0.0

> Source: https://docs.getbifrost.ai/migration-guides/v2.0.0.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating to v2.0.0: Endpoint mapping.

## Endpoint mapping

| Legacy path | Canonical path | | |
| - | - | - | - |
| `/api/teams` | `/api/governance/teams` | | |
| `/api/teams/{id}` | `/api/governance/teams/{team_id}` | | |
| `/api/teams/{id}/members` | `/api/governance/teams/{team_id}/members` | | |
| `/api/teams/{id}/members/{userId}` | `/api/governance/teams/{team_id}/members/{user_id}` | | |
| `/api/teams/{id}/customers` | `/api/governance/teams/{team_id}/customers` | | |
| `/api/teams/{id}/customers/{customerId}` | `/api/governance/teams/{team_id}/customers/{customer_id}` | | |
| `/api/customers/{id}/teams` | `/api/governance/customers/{customer_id}/teams` | | |
| `/api/users` | `/api/governance/users` | | |
| `/api/users/{id}` | `/api/governance/users/{user_id}` | | |
| `/api/users/{id}/teams` | `/api/governance/users/{user_id}/teams` | | |
| `/api/users/{id}/role` | `/api/governance/users/{user_id}/role` | | |
| `/api/users/me/permissions` | `/api/governance/users/me/permissions` | | |
| `/api/users/email/{email}` | `/api/governance/users/email/{email}` | | |
| `/api/users/email/{email}/virtual-keys` | `/api/governance/users/email/{email}/virtual-keys` | | |
| `/api/virtual-keys/{vk_id}/users` | `/api/governance/virtual-keys/{vk_id}/users` | | |
| `/api/virtual-keys/{vk_id}/users/{user_id}` | `/api/governance/virtual-keys/{vk_id}/users/{user_id}` | | |
| `/api/users/{id}/virtual-keys` | `/api/governance/users/{user_id}/virtual-keys` | | |
| `/api/access-profiles` | `/api/governance/access-profiles` | | |
| `/api/access-profiles/{id}/*` | `/api/governance/access-profiles/{profile_id}/*` | | |
| `/api/users/{id}/access-profiles/*` | `/api/governance/users/{user_id}/access-profiles/*` | | |
| `/api/roles` | `/api/governance/rbac/roles` | | |
| `/api/roles/{id}` | `/api/governance/rbac/roles/{role_id}` | | |
| `/api/roles/{id}/permissions` | `/api/governance/rbac/roles/{role_id}/permissions` | | |
| `/api/resources` | `/api/governance/rbac/resources` | | |
| `/api/operations` | `/api/governance/rbac/operations` | | |

## Endpoint mapping (cont. 1)

| Legacy path | Canonical path | | |
| - | - | - | - |
| `/api/permissions` | `/api/governance/rbac/permissions` | | |
| `/api/audit-logs` | `/api/governance/audit-logs` | | |
| `/api/audit-logs/filterdata` | `/api/governance/audit-logs/filterdata` | | |
| `/api/audit-logs/export` | `/api/governance/audit-logs/export` | | |
| `/api/audit-logs/{id}` | `/api/governance/audit-logs/{id}` | | |
| `/api/audit-logs/{id}/verify` | `/api/governance/audit-logs/{id}/verify` | | |
| `POST /api/governance/users` (policy) | `POST /api/governance/users/{user_id}/governance` | | |
| \`PUT | DELETE /api/governance/users/{user_id}\` (policy) | \`PUT | DELETE /api/governance/users/{user_id}/governance\` |

Business Unit URLs were already under `/api/governance/business-units`; only OpenAPI path-parameter names were standardized.

## Permissions

Canonical paths require the same RBAC resource and operation as the legacy alias they replace. Moving a client, script, or API key to a canonical path never requires regranting a permission, and no role loses access on upgrade. This parity is enforced by a test over the mapping table above, so it holds for every row.

One deliberate exception: listing the virtual keys attached to a user is now gated on `VirtualKeys` rather than `Users`, on both the canonical `/api/governance/users/{user_id}/virtual-keys` and its legacy alias. This endpoint returns virtual-key material, and its siblings under `/api/governance/virtual-keys/{vk_id}/users` were already gated on `VirtualKeys`. Callers that read it with a `Users`-only role or API key need `VirtualKeys:View` added.

<Note>
  The user-level policy endpoints under `/api/governance/users/{user_id}/governance` keep the `UserProvisioning` resource they had when they lived on `/api/governance/users`. They have no compatibility alias, so grant parity here comes from the resource mapping rather than from an alias.
</Note>
