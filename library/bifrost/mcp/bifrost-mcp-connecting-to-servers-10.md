---
title: "Connecting to MCP Servers: Forwarding Request Headers to MCP Servers"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connecting to MCP Servers: Forwarding Request Headers to MCP Servers."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-9.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-11.md
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connecting to MCP Servers: Forwarding Request Headers to MCP Servers.

## Forwarding Request Headers to MCP Servers

> [!NOTE]
>
> Header Forwarding is available in v1.5.0-prerelease1 and above.

By default, Bifrost does not forward incoming request headers to MCP servers during tool execution. The allowed_extra_headers field lets you define a per-client allowlist of headers that callers may inject at request time and have forwarded to that MCP server when tools are executed.

This is separate from the static headers field used for authentication:

| Field | Purpose | When sent |
| - | - | - |
| headers | Static auth credentials (API keys, tokens) | Always, on every tool call |
| allowed_extra_headers | Dynamic per-request headers from callers | Only when the caller provides them, and only if they match the allowlist |

Common use cases:

* Forwarding a user's auth token to an MCP server that enforces per-user authorization
* Passing a tenant or org ID to a multi-tenant MCP server
* Propagating trace or correlation IDs for end-to-end observability

> [!TIP]
>
> Values forwarded this way come from the caller's request, so the upstream server must treat them as untrusted input. Headers can also be injected server-side from a plugin: an identity header callers cannot spoof (for example, the signed-in user's email), or a dynamically computed value on a shared connection (for example, a short-lived service token). See [Recipe: injecting dynamic headers server-side](by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md). Plugin-injected headers pass through the same per-client allowlist.

## How It Works

1. An incoming request carries one or more headers matching a client's allowed_extra_headers pattern
2. Bifrost captures those headers from the request (using the union of all clients' allowlists)
3. At tool execution time, each client re-checks the header against its own allowlist - so the same header can be forwarded to one MCP server but not another

> [!NOTE]
>
> Headers are matched case-insensitively. The only wildcard supported is a standalone "*" (allow all headers) - partial patterns like x-tenant-* are not supported. If "*" is used, it must be the only entry in the list.

> [tab] UI
>
> Configure: Navigate to MCP Gateway, open the configuration sheet for an HTTP or SSE client, and set the Allowed Extra Headers field:
>
> Allowed Extra Headers configuration in the MCP client edit sheet
>
> Send headers: Include the allowed headers in any inference request to the LLM gateway:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -H "x-user-token: eyJhbGci..." \
>   -H "x-tenant-id: acme-corp" \
>   -d '{
>     "model": "openai/gpt-4o",
>     "messages": [{"role": "user", "content": "Look up my account details"}]
>   }'
> ```
