---
title: "Virtual MCPs: Configuration (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/virtual-mcps.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Virtual MCPs: Configuration (cont. 1)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps.md
  - by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps-4.md
---

# Virtual MCPs

> Source: https://docs.getbifrost.ai/mcp/virtual-mcps.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Virtual MCPs: Configuration (cont. 1).

## Configuration (cont. 1)

> [tab] API
>
> Base path: /api/mcp/virtual-mcps. Requires governance to be enabled.
>
> Create:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/mcp/virtual-mcps \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "Support Tools",
>     "endpoint_slug": "support-tools",
>     "description": "Ticketing + docs search",
>     "enabled": true,
>     "tools": [
>       { "mcp_client_id": "zendesk", "tool_names": ["*"] },
>       { "mcp_client_id": "docs-search", "tool_names": ["query", "get_page"] }
>     ]
>   }'
> ```
>
> Response:
>
> ```json theme={null}
> {
>   "virtual_mcp": {
>     "id": 12,
>     "name": "Support Tools",
>     "endpoint_slug": "support-tools",
>     "description": "Ticketing + docs search",
>     "enabled": true,
>     "tools": [
>       { "mcp_client_id": "zendesk", "tool_names": ["*"] },
>       { "mcp_client_id": "docs-search", "tool_names": ["query", "get_page"] }
>     ],
>     "virtual_key_ids": [],
>     "created_at": "2026-09-04T10:00:00Z",
>     "updated_at": "2026-09-04T10:00:00Z"
>   }
> }
> ```
>
> Other endpoints:
>
> | Method | Path | Description |
> | - | - | - |
> | GET | /api/mcp/virtual-mcps | List (supports search, limit, offset) |
> | GET | /api/mcp/virtual-mcps/{id} | Get one |
> | PUT | /api/mcp/virtual-mcps/{id} | Update (endpoint_slug is ignored) |
> | DELETE | /api/mcp/virtual-mcps/{id} | Delete |
> | POST | /api/mcp/virtual-mcps/{id}/virtual-keys/{vkId} | Attach to a virtual key |
> | DELETE | /api/mcp/virtual-mcps/{id}/virtual-keys/{vkId} | Detach from a virtual key |
>
> Request fields:
>
> | Field | Type | Required | Description |
> | - | - | - | - |
> | name | string | Yes | Display name |
> | endpoint_slug | string | No | Honored on create only; derived from name when omitted (a name that yields no slug, such as "!!!", then returns 400); immutable after |
> | description | string | No | Free text |
> | enabled | boolean | No | Defaults to true |

## Configuration (cont. 2)

> | tools | array | Yes | Tool specs: mcp_client_id (the client's client_id, not its name) + tool_names (["*"] = all current and future tools, [] = none) |
>
> > [!NOTE]
> >
> > Unknown mcp_client_ids, including a client's name, are rejected on save with 400. Unknown tool names are not validated on save; they're enforced at call time. A slug already used by another vMCP or a direct MCP client returns 409.
