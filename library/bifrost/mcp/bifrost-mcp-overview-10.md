---
title: "Overview: Public URL configuration when behind a proxy"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Public URL configuration when behind a proxy."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-overview.md
  - by-subject/bifrost/mcp/bifrost-mcp-overview-9.md
  - by-subject/bifrost/mcp/bifrost-mcp-overview-11.md
---

# Overview

> Source: https://docs.getbifrost.ai/mcp/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Public URL configuration when behind a proxy.

## Public URL configuration when behind a proxy

The URLs Bifrost surfaces (consent pages, header-submission pages, and the redirect_uri it registers with upstream OAuth providers) are derived from the request's Host header by default. Behind a reverse proxy, that's the proxy's internal address rather than its public one. Override with:

* mcp_external_client_url — what Bifrost registers as the redirect_uri with upstream OAuth providers

See [Reverse Proxy configuration →](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md) for the full reference and examples.

> [!WARNING]
>
> Changing mcp_external_client_url breaks already-connected per-user OAuth clients. Upstream OAuth providers lock the redirect_uri to whatever was registered during Dynamic Client Registration (RFC 7591). If you change this URL afterwards, existing clients fail with "Invalid redirect URI" at the authorize step. To recover, delete and recreate the affected MCP client so Bifrost re-runs DCR against the new URL (the [reauthorize flow](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md) reuses the registered client, so it cannot fix the mismatch on its own). For manually registered credentials, add the new redirect URI at the provider's dashboard instead, then reauthorize.

## Recommended: disable auto tool injection

When Bifrost serves both inbound LLM requests and acts as an upstream MCP server (this page), the same tools can end up being injected twice — once because the LLM Gateway auto-includes every configured MCP tool on every inference request, and once because the inbound MCP client itself fetched the tool list from /mcp. The model sees the same tool name from two sources and may behave erratically (duplicate tool calls, refusal, or confused arguments).

Turn Disable Auto Tool Injection on in your client config. MCP tools will then only be attached to inference requests when the caller explicitly opts in via the x-bf-mcp-include-tools request header (and the calling Virtual Key still has to allow them). Outbound MCP clients (Claude Desktop, Cursor, etc.) keep working because they discover tools through /mcp directly.

> [tab] Web UI
>
> 1. Navigate to Settings → MCP in the sidebar
> 2. Toggle Disable Auto Tool Injection on
> 3. Click Save
>
> Settings → MCP panel with the Disable Auto Tool Injection toggle highlighted

> [tab] API
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/config \
>   -H "Content-Type: application/json" \
>   -d '{
>     "client_config": {
>       "mcp_disable_auto_tool_inject": true
>     }
>   }'
> ```
>
> PUT /api/config merges the supplied client_config into the existing one — other fields are unchanged.

> [tab] config.json
>
> ```json theme={null}
> {
>   "client": {
>     "mcp_disable_auto_tool_inject": true
>   }
> }
> ```

After flipping it on, callers that still want auto-injected tools on the inference path can opt in per-request:

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "x-bf-mcp-include-tools: filesystem-*,github-create_issue" \
  -d '{ "model": "openai/gpt-4o", "messages": [...] }'
```

## Security Considerations

> [!WARNING]
>
> The MCP Gateway exposes tools to external clients. Consider these security measures:

## 1. Enable Virtual Key Enforcement

Always enable enforce_auth_on_inference in production:

```json theme={null}
{
  "client": {
    "enforce_auth_on_inference": true
  }
}
```

This ensures all MCP requests require a valid Virtual Key.

## 2. Use HTTPS

Deploy Bifrost behind a reverse proxy (nginx, Cloudflare, etc.) with TLS enabled:

```
MCP Client → HTTPS → Reverse Proxy → HTTP → Bifrost Gateway
```

## 3. Limit Tool Access

Use Virtual Keys to limit which tools each client can access. Follow the principle of least privilege.

## 4. Network Restrictions

Consider network-level restrictions to limit which IPs can access the MCP endpoint.
