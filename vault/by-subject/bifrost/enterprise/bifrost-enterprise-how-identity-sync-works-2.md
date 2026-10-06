---
title: "How Identity Sync Works: How claims become roles, teams, and business units"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use How Identity Sync Works: How claims become roles, teams, and business units."
relates_to: ["bifrost-enterprise-how-identity-sync-works", "bifrost-enterprise-how-identity-sync-works-3"]
---

# How Identity Sync Works

> Source: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use How Identity Sync Works: How claims become roles, teams, and business units.

## How claims become roles, teams, and business units

When Bifrost reads a token, it looks at specific **claims** (fields) and translates them into Bifrost concepts using the **attribute mappings** you configure per provider.

| Bifrost concept | Where it comes from | How multiple matches resolve |
| - | - | - |
| **Role** | `attributeRoleMappings` - rules matching a claim value to a role | Highest-privilege role wins (by default), so a user matching both Viewer and Admin becomes Admin. |
| **Teams** | `attributeTeamMappings` - rules matching claim values (often IdP groups) to teams | **All** matching rules apply; a user can be on many teams. |
| **Business units** | `attributeBusinessUnitMappings` | **All** matching rules apply. |
| **Access profiles** | Auto-attached from the resolved **role** by default; also directly mappable via `attributeAccessProfileMappings` | By default, access profiles follow the resolved **role** - change the role and the matching access profiles follow. `attributeAccessProfileMappings` lets you map claim values straight to an access profile instead, bypassing the role-derived default. Unlike team/BU mappings, this is first-match-wins - a user holds a single access profile. |
| **Identity (name, email, picture)** | Standard profile claims (`sub`, `email`, `name`, `preferred_username`, …) | Stored on the user record; protected from being overwritten by attribute mappings. |

Claim reading is flexible: values can be strings, arrays, or nested objects, and Bifrost resolves dotted paths like `realm_access.roles`. The group and role claim names default to `groups` and `roles` and are overridable per provider (`teamIdsField`, `rolesField`). See [Attribute mappings](./user-provisioning#attribute-mappings) for the full rule syntax.

***

## The sync engine, step by step

Every pull path (login, refresh, sweep) runs the same ordered sequence. Understanding it explains most of Bifrost's behavior around edge cases like partial tokens and IdP changes.

<Steps>
  <Step title="Check the freeze gate">
    If SCIM is enabled **and** set to SCIM-only mode, the engine stops here - no claim-driven change is applied. SCIM is the source of truth. (See [When SCIM is enabled](#when-scim-is-enabled).)
  </Step>

  <Step title="Enrich the claims">
    Bifrost runs an idempotent directory lookup where the provider supports it (for example, expanding a user's group membership). This runs on every path, so no single entry point sees a different view.
  </Step>

  <Step title="Resolve the user - fail closed">
    Bifrost identifies which local user this token belongs to. If that lookup fails, the sync **aborts** rather than risk applying changes to the wrong (or an unverifiable) user.
  </Step>

  <Step title="Reconcile claim memory">
    This is the key to handling partial tokens. Bifrost remembers, per attribute, what your IdP last told it. If a mapping attribute is **entirely absent** from this token, the last known value is carried forward. If it's **present** - even if empty - that value is treated as authoritative and can remove memberships. This prevents a degraded or slimmed-down token from silently stripping a user's roles and teams.
  </Step>

  <Step title="Apply teams, then business units, then role">
    Team memberships are reconciled first, then business units, then the role. Resolving the role last is what drives access-profile auto-assignment and refreshes the user's effective permissions.
  </Step>
</Steps>

A few consequences worth calling out:
