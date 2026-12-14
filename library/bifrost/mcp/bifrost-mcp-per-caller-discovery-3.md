---
title: "Per-Caller Discovery: How a caller gets their tools"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/per-caller-discovery.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Per-Caller Discovery: How a caller gets their tools."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md
  - by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery-4.md
---

# Per-Caller Discovery

> Source: https://docs.getbifrost.ai/mcp/per-caller-discovery.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Per-Caller Discovery: How a caller gets their tools.

## How a caller gets their tools

```mermaid theme={null}
graph TD
    A[A caller's request can reach the server] --> B{Caller has a discovery?}
    B -->|Yes| C[Their own tools, prompts and resources]
    B -->|No| D["Offered one tool: notion-connect"]
    D --> E{Model calls it. Caller has a credential?}
    E -->|Yes| F[Bifrost discovers with it and keeps the discovery]
    E -->|No| G[The tool result is the sign-in link]
    G --> H[Caller signs in or submits their header values]
    H --> F
    F --> C
```

## The connect tool

Until a caller has a discovery for a server, Bifrost offers them one tool in its place, <server>-connect (for example notion-connect). Bifrost answers the call itself; it never reaches the upstream server. Its result is always a normal tool result:

* The caller has a credential: Bifrost discovers the server's tools with it and keeps them as the caller's discovery. The result reads Connected to notion: 12 tools are available from your next turn.
* The caller has none yet: the result is the sign-in link, the same mcp_auth_required message a tool call returns (see [How per-user auth works](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md)). Its description tells the model to give the link to the user exactly as returned.
* The caller is already connected: Already connected to notion; its tools are in your tool list.

Once the caller has a discovery, their tools replace the connect tool. In an [agent mode](by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md) loop that happens from the next turn, and connect calls run there without waiting for approval.

A caller is offered a server's connect tool when the server is enabled and verified, allows at least one tool (tools_to_execute is not empty), and is reachable by the request: in its client list, and named by its tool list when it carries one. A virtual key may call it when it allows at least one of that server's tools, since no key can name a tool its caller has not discovered yet. In [code mode](by-subject/bifrost/mcp/bifrost-mcp-code-mode.md), the connect tool is offered as a direct tool, not as a code binding.

> [!NOTE]
>
> If the upstream server has its own tool named connect, its name on Bifrost is also <server>-connect. Once the caller's discovery holds that tool, the name is the upstream tool's.

## At sign-in

Per-User OAuth and Per-User Headers callers don't need the connect tool after signing in. Bifrost discovers their tools as part of the sign-in (the OAuth callback, or submitting their header values), so their next request has them.

Token Exchange callers have no sign-in step: their first discovery is made through the connect tool, with their exchanged identity token.

If discovery fails at sign-in, for example because the upstream server is down, the sign-in still succeeds: the credential is stored. The page shows Discovery not finished yet, and the caller is offered the connect tool, which retries. Over the API, the per-user headers submit response carries a discovery_error field in that case.

## What each caller sees

A caller is served only their own discovery of the server, on both the LLM Gateway and the MCP Gateway (/mcp). On /mcp, the tools, prompts, resources and resource templates a caller lists are their own, with their own descriptions and schemas. A name the caller does not hold behaves as if it did not exist, so calling names reveals nothing about another caller's account.

The server's own settings still apply to every caller's tools, by tool name: which tools are enabled (tools_to_execute), which run without approval (tools_to_auto_execute), and their pricing. Request-level [filters](by-subject/bifrost/mcp/bifrost-mcp-filtering.md) can only narrow that further. In the server's Tools settings, these are set on the names seen in callers' discoveries so far (see Seeing what callers have); "*" covers names no caller has yet.
