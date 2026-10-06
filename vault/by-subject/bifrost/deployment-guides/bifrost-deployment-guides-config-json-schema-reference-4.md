---
title: "Schema Reference: `access_profiles`"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Schema Reference: `access_profiles`."
relates_to: ["bifrost-deployment-guides-config-json-schema-reference", "bifrost-deployment-guides-config-json-schema-reference-3", "bifrost-deployment-guides-config-json-schema-reference-5"]
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Schema Reference: `access_profiles`.

## `access_profiles`

Enterprise-only. Defines access profile templates that can later be attached to roles/users.

```json theme={null}
{
  "access_profiles": [
    {
      "name": "platform-default",
      "description": "Default platform profile",
      "is_active": true,
      "tags": ["platform", "default"],
      "provider_configs": [
        {
          "provider_name": "openai",
          "all_models_allowed": false,
          "allowed_models": ["gpt-4o", "gpt-4o-mini"]
        }
      ],
      "virtual_mcps": [
        { "virtual_mcp_name": "Platform Tools" }
      ],
      "mcp_configs": [
        { "mcp_client_id": "github", "tools_to_execute": ["create_pull_request", "list_issues"] }
      ]
    }
  ]
}
```

A profile grants MCP access through two keys:

| Field | Type | Description |
| - | - | - |
| `virtual_mcps` | array | [Virtual MCPs](#mcp-virtual_mcps) the profile grants, as `{ "virtual_mcp_name": "<name>" }`. The name is resolved on startup and one that matches no Virtual MCP is refused. An explicit empty array detaches every Virtual MCP from the profile. |
| `mcp_configs` | array | Per-client tool allowlists, as `{ "mcp_client_id": <id or name>, "tools_to_execute": [...] }`. `["*"]` means all of that client's tools including ones added later, `[]` means none, and a named list means only those tools. Client names are resolved to client ids at startup. |

<Note>
  `virtual_mcp_id` is accepted as an alternative to `virtual_mcp_name` and wins when both are set.
  Ids are assigned by the database, so prefer the name in a file that has to be portable across
  environments.
</Note>

## `access_profiles` (cont. 1)

<Note>
  `mcp_tool_groups`, `mcp_servers`, and `mcp_tool_overrides` are the deprecated former spellings.
  They are still read and folded into `virtual_mcps` / `mcp_configs` at load time, with a warning in
  the startup logs. `mcp_tool_groups` is ignored when `virtual_mcps` is present; `mcp_servers`
  becomes a `["*"]` allowlist for each listed client, except where `mcp_configs` already names that
  client. The new model has no exclude concept, so an `mcp_tool_overrides` entry with
  `"action": "exclude"` only narrows the tools Bifrost can enumerate for that client.
</Note>

***

## `governance.roles`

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
| `name` | string | Role name. Identity field — renaming declares a different role. |
| `description` | string | Optional free-text description. |
| `dac` | string | Role-level [data access scope](/enterprise/data-access-control): `own-data`, `team-data`, or `all-data`. |
| `entity_dac` | object | Per-resource scope overrides, keyed by resource name (same names as `permissions`, below). Resources not listed follow `dac`. Applied as a **full replace** — removing `entity_dac` clears every override on the next sync. |
| `access_profiles` | string\[] | Names of every [access profile](/enterprise/access-profiles) this role grants. A role grants **all** of them, and users with the role receive each one. |
| `access_profile` | string | **Deprecated** — single-profile form, kept for existing files. Ignored whenever `access_profiles` is set. |
| `permissions` | array | `{ resource, operation }` pairs granted to the role. Both values are case-sensitive — see below. |
