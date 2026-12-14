---
title: "Per-User Headers: Setup"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Per-User Headers: Setup."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers-3.md
---

# Per-User Headers

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Per-User Headers: Setup.

## Setup

The admin configures the MCP client once, declaring the schema (header names) end-users will need to fill in. During setup, Bifrost asks the admin for sample values, runs a one-time upstream verify, and discovers the tool list, the same as the per-user OAuth setup pattern, just with a values form instead of an OAuth popup. The sample values are then retained as the admin discovery credential used to keep the tool list fresh, whether they come with the create call or through the verify-headers flow.

> [tab] Web UI
>
> 1. Navigate to MCP Gateway in the sidebar
> 2. Click New MCP Server
> 3. Pick HTTP as the connection type, fill in the Connection URL
> 4. Set Auth Type to Per-User Headers
> 5. Fill in Required Headers — comma-separated list of header names each caller must supply (e.g. X-API-Key, X-Tenant-ID). Values are submitted per-user — never stored on this MCP config.
> 6. (Optional) Fill in Static Headers — admin-set headers that accompany every per-user request (e.g. a fixed tenant ID). These are visible to plugins; the per-user values aren't.
> 7. Click Create — a dialog opens asking for sample header values to run a one-time verify
> 8. Enter sample values, click Run Test
> 9. On success, the MCP client is persisted with the discovered tool list
>
> Per-user headers verify dialog asking the admin for sample values before persisting the MCP client

## Setup (cont. 1)

> [tab] API
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/mcp/client \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "acme_api",
>     "connection_type": "http",
>     "connection_string": "https://api.acme.example.com/mcp",
>     "auth_type": "per_user_headers",
>     "per_user_header_keys": ["X-API-Key", "X-Tenant-ID"],
>     "user_headers": {
>       "X-API-Key":   "your-admin-sample-key",
>       "X-Tenant-ID": "your-admin-sample-tenant"
>     },
>     "headers": {
>       "X-Region": { "value": "us-east-1" }
>     },
>     "tools_to_execute": ["*"]
>   }'
> ```
>
> | Field | Type | Purpose |
> | - | - | - |
> | per_user_header_keys | string[] | Required header names end-users must supply. The schema. |
> | user_headers | map[string]string | Admin's sample values for the one-time verify. Retained as the admin discovery credential for periodic and on-demand tool-list refresh; never used for end-user tool calls. Not retained when per_user_discovery is true (see [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md)). |
> | headers | map[string]EnvVar | Optional static admin headers that accompany every per-user request. |
>
> On success, Bifrost runs the upstream verify with user_headers, attaches the discovered tools, persists the MCP client, and returns:
>
> ```json theme={null}
> {
>   "status": "success",
>   "message": "MCP client registered. 12 tools discovered. Each user will submit their own headers on first tool use."
> }
> ```
>
> If the verify fails, the call returns 422 Unprocessable Entity with the upstream error — nothing is persisted.
