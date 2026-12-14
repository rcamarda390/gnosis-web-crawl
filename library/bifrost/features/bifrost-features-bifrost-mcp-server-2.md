---
title: "Bifrost MCP Server: Connect a client"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/bifrost-mcp-server.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Bifrost MCP Server: Connect a client."
relates_to:
  - by-subject/bifrost/features/bifrost-features-bifrost-mcp-server.md
  - by-subject/bifrost/features/bifrost-features-bifrost-mcp-server-3.md
---

# Bifrost MCP Server

> Source: https://docs.getbifrost.ai/features/bifrost-mcp-server.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Bifrost MCP Server: Connect a client.

## Connect a client

The server speaks MCP over Streamable HTTP. Point a client at <Bifrost URL>/v1/mcp and send a management credential in the Authorization header (see Authentication).

> [tab] Claude Code
>
> ```bash theme={null}
> claude mcp add --transport http bifrost https://bifrost.example.com/v1/mcp \
>   --header "Authorization: Basic $(printf 'admin:your-password' | base64)"
> ```

> [tab] mcp.json
>
> Cursor and most other MCP clients accept a remote server in this shape:
>
> ```json theme={null}
> {
>   "mcpServers": {
>     "bifrost": {
>       "url": "https://bifrost.example.com/v1/mcp",
>       "headers": {
>         "Authorization": "Basic YWRtaW46eW91ci1wYXNzd29yZA=="
>       }
>     }
>   }
> }
> ```
>
> The value after Basic is the base64 of admin:your-password.

Behind a base path, the URL carries it: https://bifrost.example.com/bifrost/v1/mcp. Locally, use http://localhost:8080/v1/mcp.

### Inference tools and virtual keys

Tool calls forward the headers your client sent, so headers that steer inference work as they do on a direct request. To have inference tools such as createChatCompletion run under a [virtual key](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md), with its budgets, rate limits and routing, send the key in x-bf-vk alongside the management credential:

```bash theme={null}
claude mcp add --transport http bifrost https://bifrost.example.com/v1/mcp \
  --header "Authorization: Basic $(printf 'admin:your-password' | base64)" \
  --header "x-bf-vk: sk-bf-your-virtual-key"
```

## Authentication

/v1/mcp sits behind the same authentication as the management API (/api), and every MCP message needs a management credential, tools/list included:

| Credential | How to send it | When |
| - | - | - |
| Admin username and password | Authorization: Basic <base64 of username:password> | Dashboard authentication is on |
| Dashboard session token | Authorization: Bearer <token> from POST /api/session/login | Dashboard authentication is on |
| Setup token | X-Bifrost-Setup-Token: <token> | Before dashboard authentication is turned on (the OSS setup lock). Set with setup_token in config.json or BIFROST_SETUP_TOKEN |

* A virtual key alone is refused. A request whose only credential is a virtual key gets 401 with a message saying to send a management credential alongside it. Send the virtual key in x-bf-vk next to one, as shown above.
* Every tool call is checked again. A call runs through the full middleware chain of the route it reaches, with your forwarded headers, the same way a direct request to that route would.
* Cookies are not forwarded. A tool call never rides a browser's dashboard session, so a web page cannot act through /v1/mcp with an administrator's cookie. Use the Authorization header.
