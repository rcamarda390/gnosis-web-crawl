---
title: "Schema Reference: governance.roles"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Schema Reference: governance.roles."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-6.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-8.md
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Schema Reference: governance.roles.

## governance.roles

Enterprise-only. Declares RBAC roles, the access profiles they grant, their data access scope, and their permissions.

```json theme={null}
{
  "governance": {
    "roles": [
      {
        "name": "engineer",
        "description": "Product engineers",
        "dac": "team-data",
        "entity_dac": { "PromptRepository": "all-data" },
        "access_profiles": ["Engineering Baseline", "Opus Pilot"],
        "permissions": [
          { "resource": "VirtualKeys", "operation": "View" },
          { "resource": "PromptRepository", "operation": "Create" }
        ]
      }
    ]
  }
}
```

| Field | Type | Description |
| - | - | - |
| name | string | Role name. Identity field — renaming declares a different role. |
| description | string | Optional free-text description. |
| dac | string | Role-level [data access scope](by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md): own-data, team-data, business-unit-data, customer-data, or all-data. Defaults to all-data. A role with any other value is skipped with a warning in the startup logs. |
| entity_dac | object | Per-resource scope overrides, keyed by resource name (same names as permissions, below), taking the same values as dac. Resources not listed follow dac. Applied as a full replace — removing entity_dac clears every override on the next sync. An entry with an invalid value is skipped with a warning. |
| access_profiles | string\[] | Names of every [access profile](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md) this role grants. A role grants all of them, and users with the role receive each one. |
| access_profile | string | Deprecated — single-profile form, kept for existing files. Ignored whenever access_profiles is set. |
| permissions | array | { resource, operation } pairs granted to the role. Both values are case-sensitive — see below. |

## governance.roles (cont. 1)

Resource and operation names must match Bifrost's own spelling exactly. Resources are PascalCase - VirtualKeys, PromptRepository, Teams, Customers, BusinessUnits, AccessProfiles, Users, RBAC, APIKeys, Logs, AuditLogs, MCPGateway, RoutingRules, GuardrailsConfig, and so on. Operations are normally Create, View, Update, and Delete; a few resources add their own, such as Reveal on Logs, Download on AuditLogs, and CreateStandalone on VirtualKeys.

> [!WARNING]
>
> A permission Bifrost does not recognise is skipped with a warning in the startup logs, not
> rejected. A misspelling like virtual_keys or read leaves the role without that permission
> instead of failing the sync, so check the logs after editing this section.

The access_profiles list is the full set of profiles the role grants. On each sync Bifrost attaches any that are missing and removes any that are no longer listed, so editing the list is how you change what a role grants. Note that an explicit empty list ("access_profiles": []) means "grant nothing" and removes every profile from the role — leaving the field out entirely is different, and falls back to the deprecated access_profile.

> [!NOTE]
>
> Switching a role from access_profile: "X" to access_profiles: ["X"] is a no-op — Bifrost treats
> the two as the same declaration, so nothing re-syncs on upgrade.
