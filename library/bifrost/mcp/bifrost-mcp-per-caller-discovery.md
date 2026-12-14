---
title: "Per-Caller Discovery"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/per-caller-discovery.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Per-Caller Discovery."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery-2.md
---

# Per-Caller Discovery

> Source: https://docs.getbifrost.ai/mcp/per-caller-discovery.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Per-Caller Discovery.

> Serve each caller of a per-user MCP server the tools, prompts and resources their own account has, discovered with their own credential.

## Overview

By default, a per-user MCP server shows every caller the same tools: the ones Bifrost discovered with the admin's credential when the server was verified. Each caller's own credential is used only to run their tool calls.

Some servers return different tools to different accounts, for example by workspace, plan or role. With Per-Caller Discovery on (per_user_discovery: true), Bifrost discovers each caller's tools, prompts, resources and server instructions with that caller's own credential, and serves each caller only what their account has. The server then keeps no admin credential and no discovery of its own.

| | Off (default) | On |
| - | - | - |
| Tools a caller sees | What the admin credential discovered | What their own credential discovered |
| Admin credential | Kept, used only to refresh the tool list | Not kept: the admin's step only verifies the server |
| Periodic tool sync | Every tool_sync_interval | None: each caller's discovery is made when they connect |
| Before a caller connects | The full tool list; a tool call returns a sign-in link | One tool, <server>-connect |

Per-Caller Discovery applies to the per-user auth types: [Per-User OAuth](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md), [Per-User Headers](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers.md) and [Token Exchange](by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange.md). It does not apply to [OpenAPI servers](by-subject/bifrost/mcp/bifrost-mcp-openapi-servers.md), whose tools come from their OpenAPI document.

> [!NOTE]
>
> A discovery is kept per user or per virtual key. A caller identified only by x-bf-mcp-session-id (see [Identity modes](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md)) has none, so a server with Per-Caller Discovery on offers them none of its tools.

## Turn it on

> [tab] Web UI
>
> On a new server:
>
> 1. Navigate to MCP Gateway in the sidebar and click New MCP Server
> 2. Pick HTTP as the connection type and fill in the Connection URL
> 3. Set Auth Type to Per-User OAuth 2.0, Per-User Headers or Token Exchange (On-Behalf-Of), and fill in its fields
> 4. Turn on Per-Caller Discovery
> 5. Click Create and complete the admin's one-time step. With Per-Caller Discovery on, it only verifies the server (see Verification)
>
> New MCP server form with a per-user auth type selected and the Per-Caller Discovery toggle turned on
>
> On an existing server:
>
> 1. Open the server's actions menu (⋯) in MCP Gateway and click Edit
> 2. On the General tab, turn Per-Caller Discovery on or off
> 3. Read the warning under the toggle: it says what saving deletes (see Turning it on or off)
> 4. Click Save
>
> MCP server edit sheet, General tab, with Per-Caller Discovery just turned on and the warning about what saving deletes
>
> With Per-Caller Discovery on, the Tool sync interval field on the same tab is disabled: the server keeps no discovery of its own to sync.
