---
title: "Schema Reference: mcp (cont. 5)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Schema Reference: mcp (cont. 5)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-11.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-13.md
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Schema Reference: mcp (cont. 5).

## mcp (cont. 5)

> [!WARNING]
>
> Enterprise only: auth_type: "token_exchange" in config.json is rejected on OSS — the client is skipped entirely at boot with an error logged naming it. Declare token_exchange clients via the API/Web UI on an enterprise deployment instead if you need them in a non-enterprise config.json environment during a migration.

> [!WARNING]
>
> Migration note: oauth_config_id is no longer a valid field on MCP client entries in config.json. Older guidance for shared OAuth suggested checking it in after completing an OAuth flow — remove it from existing config files (declare an oauth_config block instead, or leave the client to the dashboard). Bifrost now ignores the field if present (with a warning at boot): the OAuth link is managed server-side and survives restarts and config re-syncs on its own, and $schema-based editor/CI validation rejects the field.

Clients declared with auth_type in {oauth, per_user_oauth, per_user_headers, token_exchange} boot into a pending_verification state. The MCP Gateway UI surfaces an Authorize / Verify CTA on each pending row; one admin click runs the same verification flow the Web UI Create form uses, after which the client transitions to healthy. The same steps are scriptable via POST /api/mcp/client/{id}/initiate-verification (OAuth types), POST /api/mcp/client/{id}/verify-headers (per-user headers), or POST /api/mcp/client/{id}/verify-exchange (token exchange). Verified state is server-side and survives restarts and config re-syncs. Immutable fields (auth_type, connection_type, connection_string, stdio_config, oauth_config) cannot be changed after creation — file edits to them are ignored with a boot warning naming the fields, matching the update API; delete and re-declare the client to change them. See [MCP Auth](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md) and [Connections, States & Lifecycles](by-subject/bifrost/mcp/bifrost-mcp-connections.md).

## mcp.virtual_mcps

Virtual MCPs bundle tools from one or more client_configs into a single endpoint served at /mcp/<endpoint_slug> and attachable to virtual keys. Reconciled into the config store at load.

```json theme={null}
{
  "mcp": {
    "virtual_mcps": [
      {
        "name": "Support Tools",
        "endpoint_slug": "support-tools",
        "enabled": true,
        "tools": [
          { "mcp_client_name": "zendesk", "tool_names": ["*"] },
          { "mcp_client_name": "docs-search", "tool_names": ["query", "get_page"] }
        ],
        "virtual_key_ids": ["vk-support"]
      }
    ]
  }
}
```

| Field | Type | Description |
| - | - | - |
| id | integer | Positive integer (>= 1). When set, the reconciler matches by this ID first and falls back to name when no stored vMCP has that ID; a name match keeps its existing stored ID |
| name | string | Required. Display name (unique) |
| endpoint_slug | string | Lowercase URL-safe kebab-case (pattern ^[a-z0-9]+(-[a-z0-9]+)*$) path served at /mcp/<endpoint_slug>. Derived from the name when omitted; immutable after creation; unique across vMCPs and direct MCP clients |
| description | string | Free text |
| enabled | boolean | Defaults to true. A disabled vMCP is not served |
| tools | array | Required, at least one entry. Each item needs mcp_client_id or mcp_client_name, plus tool_names (["*"] = all current and future tools, [] = none) |
| virtual_key_ids | string\[] | Virtual keys the vMCP is attached to |

When source_of_truth is config.json and mcp.virtual_mcps is present, it is authoritative for vMCPs: any stored vMCP absent from it is removed, and an explicit "virtual_mcps": [] prunes them all. Omitting mcp.virtual_mcps leaves stored vMCPs unchanged. In split mode the file creates and updates vMCPs but never prunes runtime-managed ones. See [Source of Truth](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md).
