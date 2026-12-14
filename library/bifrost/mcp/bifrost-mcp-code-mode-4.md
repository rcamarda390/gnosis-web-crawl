---
title: "Code Mode: Code Mode on a server's own endpoint"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/code-mode.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Code Mode: Code Mode on a server's own endpoint."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode.md
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode-3.md
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode-5.md
---

# Code Mode

> Source: https://docs.getbifrost.ai/mcp/code-mode.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Code Mode: Code Mode on a server's own endpoint.

## Code Mode on a server's own endpoint

Each MCP server is also served on its own endpoint, /mcp/<slug> (see [Direct MCP client endpoints](by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps.md)). By default that endpoint follows Code Mode Server. You can set it separately, for example to keep Code Mode on the shared /mcp endpoint while a client that connects only to this server calls its tools directly.

The setting applies only to the server's own endpoint. /mcp, Virtual MCP endpoints and LLM requests always follow Code Mode Server.

| Option | server_type_on_slug | On /mcp/<slug> |
| - | - | - |
| Inherit (default) | inherit | Same as Code Mode Server |
| Code Mode | enabled | The four Code Mode tools |
| Direct tools | disabled | The server's own tools, called directly |

> [tab] Web UI
>
> 1. Navigate to MCP Gateway in the sidebar
> 2. Click on a client row to open the configuration sheet
> 3. In the Server Behavior section, pick an option in Code Mode behaviour on /mcp/\<slug>. Inherit shows whether it currently resolves to Enabled or Disabled.
> 4. Click Save Changes
>
> Code Mode behaviour on a server's own endpoint
>
> When an override is set, the server's details show it as a badge.

> [tab] API
>
> ```bash theme={null}
> # Code Mode on /mcp, direct tools on the server's own endpoint
> curl -X POST http://localhost:8080/api/mcp/client \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "youtube",
>     "connection_type": "http",
>     "connection_string": "http://localhost:3001/mcp",
>     "tools_to_execute": ["*"],
>     "is_code_mode_client": true,
>     "server_type_on_slug": "disabled"
>   }'
>
> # Change it later; "inherit" goes back to following is_code_mode_client
> curl -X PUT http://localhost:8080/api/mcp/client/{id} \
>   -H "Content-Type: application/json" \
>   -d '{
>     "server_type_on_slug": "inherit"
>   }'
> ```

## Code Mode on a server's own endpoint (cont. 1)

> [tab] config.json
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "youtube",
>         "connection_type": "http",
>         "connection_string": "http://localhost:3001/mcp",
>         "tools_to_execute": ["*"],
>         "is_code_mode_client": true,
>         "server_type_on_slug": "disabled"
>       }
>     ]
>   }
> }
> ```

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   mcp:
>     enabled: true
>     clientConfigs:
>       - name: "youtube"
>         connectionType: "http"
>         httpConfig:
>           url: "http://localhost:3001/mcp"
>         toolsToExecute: ["*"]
>         isCodeModeClient: true
>         serverTypeOnSlug: "disabled"
> ```

> [!NOTE]
>
> This setting only matters when Bifrost serves the server through the MCP gateway. The Go SDK has no per-server endpoint, so it always follows IsCodeModeClient.

## The Four Code Mode Tools

When Code Mode clients are connected, Bifrost automatically adds four meta-tools to every request:

> [!NOTE]
>
> When the request carries a virtual key, listToolFiles, readToolFile, and getToolDocs only show the tools that key is allowed to execute (its MCP tools_to_execute grant), on every route including POST /v1/mcp/tool/execute. A tool the key does not grant does not appear in discovery; grant it on the key to make it visible. Requests without a virtual key see every code mode tool, as before.
