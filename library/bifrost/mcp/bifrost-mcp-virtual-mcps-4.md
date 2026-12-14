---
title: "Virtual MCPs: Configuration (cont. 3)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/virtual-mcps.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Virtual MCPs: Configuration (cont. 3)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps.md
  - by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps-3.md
  - by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps-5.md
---

# Virtual MCPs

> Source: https://docs.getbifrost.ai/mcp/virtual-mcps.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Virtual MCPs: Configuration (cont. 3).

## Configuration (cont. 3)

> [tab] config.json
>
> Virtual MCPs are declared under mcp.virtual_mcps. They are reconciled into the config store at load and served at /mcp/<endpoint_slug>:
>
> ```json theme={null}
> {
>   "mcp": {
>     "virtual_mcps": [
>       {
>         "name": "Support Tools",
>         "endpoint_slug": "support-tools",
>         "description": "Ticketing + docs search",
>         "enabled": true,
>         "tools": [
>           { "mcp_client_name": "zendesk", "tool_names": ["*"] },
>           { "mcp_client_name": "docs-search", "tool_names": ["query", "get_page"] }
>         ],
>         "virtual_key_ids": ["vk-support"]
>       }
>     ]
>   }
> }
> ```
>
> | Field | Type | Required | Description |
> | - | - | - | - |
> | id | integer | No | Positive integer (>= 1). When set, the reconciler matches by this ID first and falls back to name when no stored vMCP has that ID; a name match keeps its existing stored ID |
> | name | string | Yes | Display name (unique) |
> | endpoint_slug | string | No | Lowercase URL-safe kebab-case (pattern ^[a-z0-9]+(-[a-z0-9]+)*$) path served at /mcp/<endpoint_slug>. Derived from the name when omitted; immutable after creation; unique across vMCPs and direct MCP clients |
> | description | string | No | Free text |
> | enabled | boolean | No | Defaults to true. A disabled vMCP is not served |
> | tools | array | Yes | At least one entry. Each item needs mcp_client_id or mcp_client_name, plus tool_names (["*"] = all current and future tools, [] = none) |
> | virtual_key_ids | string\[] | No | Virtual keys the vMCP is attached to |
>
> When source_of_truth is config.json and mcp.virtual_mcps is present, it is authoritative for vMCPs: any stored vMCP absent from it is removed, and an explicit "virtual_mcps": [] prunes them all. Omitting mcp.virtual_mcps leaves stored vMCPs unchanged. In split mode the file creates and updates vMCPs but never prunes runtime-managed ones.
>
> > [!NOTE]
> >

## Configuration (cont. 4)

> > mcp.tool_groups is the deprecated former name for this key and is kept for backward compatibility. It carries legacy attachment arrays (team_ids, customer_ids, user_ids, provider_names, api_key_ids) and does not expose endpoint_slug. Prefer mcp.virtual_mcps for new setups; when both keys are present, mcp.virtual_mcps wins and mcp.tool_groups is ignored.
>
> The same fields are available in the Helm chart under bifrost.mcp.virtualMcps (camelCase keys, e.g. endpointSlug, virtualKeyIds), which renders into mcp.virtual_mcps.

## Assigning to virtual keys

A vMCP is only reachable through the virtual keys it's attached to. Attach from the vMCP's Access tab, from the virtual key's Virtual MCP Server Configurations section, or via the attach/detach API.

> [!NOTE]
>
> On enterprise, [access profiles](by-subject/bifrost/enterprise/bifrost-enterprise-virtual-mcps.md) are a second way to grant a vMCP: every user in the profile reaches it through their auto-allocated keys, without a direct attachment.

Attaching a vMCP to a key changes what that key sees on both paths:

* MCP gateway - the key can now reach /mcp/<slug> (previously 403), and that slug returns only this vMCP's tools.
* LLM gateway - the vMCP's tools are added to the key's tool union that the model sees, alongside any tools the key already grants directly.

Detaching reverses both. A tool reachable both directly and via a vMCP appears once, not duplicated.

## Direct MCP client endpoints

Individual MCP clients can also be served directly at /mcp/<slug> using their own endpoint_slug, in the same namespace as Virtual MCPs. When a client connects to a slug, Bifrost resolves it as a Virtual MCP first, then falls back to a single MCP client. This is why slugs must be unique across both. Use a direct client endpoint to expose one server as-is; use a Virtual MCP to curate and combine tools across servers.
