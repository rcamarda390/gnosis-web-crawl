---
title: "Connecting to MCP Servers: Max Protocol Version (cont. 2)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connecting to MCP Servers: Max Protocol Version (cont. 2)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-8.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-10.md
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connecting to MCP Servers: Max Protocol Version (cont. 2).

## Max Protocol Version (cont. 2)

> [tab] config.json
>
> ```json theme={null}
> {
>   "mcp": {
>     "max_protocol_version": "auto",
>     "client_configs": [
>       {
>         "name": "legacy_tools",
>         "connection_type": "http",
>         "connection_string": "https://legacy-mcp.example.com/mcp",
>         "tools_to_execute": ["*"],
>         "max_protocol_version": "2025-06-18"
>       }
>     ]
>   }
> }
> ```
>
> Omitting mcp.max_protocol_version keeps the stored value; it never clears it. A client_configs[] entry without max_protocol_version follows the global setting, unless a version was set for that server in the Web UI or API; that override stays until you choose Use global setting (or send "max_protocol_version": "").

> [tab] Go SDK
>
> ```go theme={null}
> mcpConfig := &schemas.MCPConfig{
>     MaxProtocolVersion: "auto",
>     ClientConfigs: []*schemas.MCPClientConfig{
>         { Name: "legacy_tools", MaxProtocolVersion: "2025-06-18", /* ... */ },
>     },
> }
> ```

## Environment Variables

Use environment variables for sensitive configuration values:

Gateway (config.json):

```json theme={null}
{
  "name": "secure_api",
  "connection_type": "http",
  "connection_string": "env.SECURE_MCP_URL"
}
```

Go SDK:

```go theme={null}
{
    Name:             "secure_api",
    ConnectionType:   schemas.MCPConnectionTypeHTTP,
    ConnectionString: bifrost.Ptr(os.Getenv("SECURE_MCP_URL")),
}
```

Environment variables are:

* Automatically resolved during client connection
* Redacted in API responses and UI for security
* Validated at startup to ensure all required variables are set

## Egress Proxies

HTTP and SSE MCP connections honor the standard HTTP_PROXY, HTTPS_PROXY, and NO_PROXY variables from the Bifrost process environment, the same way every other outbound HTTP client in the process does. This is how a deployment with no direct internet route (a locked-down VPC, or a pod behind a corporate egress proxy) reaches a public MCP server. Set the variables on the container or task definition; a NO_PROXY entry keeps an internal MCP server on the direct path.

The network_config.proxy_config block in config.json does not apply to MCP connections. Its enable_for_* flags cover inference, SCIM, and API clients only.

The link-local and cloud-metadata block still applies when a proxy is in use: a connection string whose host is a link-local or metadata IP literal is refused before the proxy is contacted. A hostname on the proxied path is handed to the proxy unresolved, so Bifrost itself does not need to resolve public DNS in a proxy-only deployment.
