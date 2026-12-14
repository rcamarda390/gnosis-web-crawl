---
title: "Connecting to MCP Servers: Gateway Setup (cont. 3)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connecting to MCP Servers: Gateway Setup (cont. 3)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-4.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-6.md
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connecting to MCP Servers: Gateway Setup (cont. 3).

## Gateway Setup (cont. 3)

> [tab] config.json
>
> Configure MCP clients in your config.json:
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "filesystem",
>         "connection_type": "stdio",
>         "is_ping_available": true,
>         "stdio_config": {
>           "command": "npx",
>           "args": ["-y", "@anthropic/mcp-filesystem"],
>           "envs": ["HOME", "PATH"]
>         },
>         "tools_to_execute": ["*"]
>       },
>       {
>         "name": "web_search",
>         "connection_type": "http",
>         "connection_string": "env.WEB_SEARCH_MCP_URL",
>         "is_ping_available": false,
>         "tools_to_execute": ["search", "fetch_url"]
>       },
>       {
>         "name": "database",
>         "connection_type": "sse",
>         "connection_string": "https://db-mcp.example.com/sse",
>         "is_ping_available": true,
>         "tools_to_execute": []
>       }
>     ]
>   }
> }
> ```
>
> > [!NOTE]
> >
> > Use env.VARIABLE_NAME syntax to reference environment variables for sensitive values like URLs with API keys.
>
> > [!NOTE]
> >
> > Through the API (POST /api/mcp/client, PUT /api/mcp/client/{id}), env. and vault. references in headers, oauth_config.client_id / client_secret, token_exchange.client_id / client_secret, and tls_config.ca_cert_pem require an authenticated admin. On POST /api/mcp/client the same applies to connection_string; PUT cannot change connection_string. With dashboard auth disabled or unconfigured these requests answer 403 and name the fields; send literal values, enable dashboard authentication, or define the client in config.json, where references are always accepted.
>
> #### Auth-aware clients in config.json
>
> All six auth types can be declared in config.json. The four that need an admin verification step (oauth, per_user_oauth, per_user_headers, token_exchange) boot into a pending_verification runtime state and surface an admin CTA in the MCP Gateway UI:
>
> ```json theme={null}
> {

## Gateway Setup (cont. 4)

>   "mcp": {
>     "client_configs": [
>       {
>         "name": "google-drive-shared",
>         "connection_type": "http",
>         "connection_string": "https://mcp.google.com/drive",
>         "auth_type": "oauth",
>         "oauth_config": {
>           "client_id": "your-client-id",
>           "client_secret": "env.GOOGLE_OAUTH_CLIENT_SECRET",
>           "scopes": ["drive.readonly"]
>         },
>         "tools_to_execute": ["*"]
>       },
>       {
>         "name": "github-per-user",
>         "connection_type": "http",
>         "connection_string": "https://mcp.github.com/v1",
>         "auth_type": "per_user_oauth",
>         "oauth_config": { "scopes": ["repo"] },
>         "tools_to_execute": ["*"]
>       },
>       {
>         "name": "internal-api",
>         "connection_type": "http",
>         "connection_string": "https://api.internal.example.com/mcp",
>         "auth_type": "per_user_headers",
>         "per_user_header_keys": ["authorization", "x-tenant-id"],
>         "tools_to_execute": ["*"]
>       }
>     ]
>   }
> }
> ```
>
> For oauth / per_user_oauth, the oauth_config block is optional and each inner field is optional — RFC 8414 discovery and RFC 7591 dynamic client registration fill the gaps off connection_string at admin-click time. See [MCP Auth](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md) for the per-auth-type details and the post-boot verification UX.
>
> > [!NOTE]
> >
> > Deleting a config.json-declared client from the dashboard is temporary: the file entry recreates it at the next restart (freshly, in pending_verification for auth types that need verification). For a permanent delete, remove the entry from config.json as well.
