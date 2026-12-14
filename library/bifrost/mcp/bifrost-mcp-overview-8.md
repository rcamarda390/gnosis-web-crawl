---
title: "Overview: Dynamic Tool Discovery"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Dynamic Tool Discovery."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-overview.md
  - by-subject/bifrost/mcp/bifrost-mcp-overview-7.md
  - by-subject/bifrost/mcp/bifrost-mcp-overview-9.md
---

# Overview

> Source: https://docs.getbifrost.ai/mcp/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Dynamic Tool Discovery.

## Dynamic Tool Discovery

Tools are discovered from MCP servers during:

1. Client Connection - Initial ListTools request
2. Runtime Updates - When a server announces a change, and on a periodic sync
3. Configuration Changes - When tools\_to\_execute is updated

The MCP Server dynamically updates its tool registry from the tool manager.

An MCP server can announce that its tools, prompts or resources changed. Bifrost listens for this on persistent connections and refreshes that server straight away, and MCP clients connected to Bifrost's gateway that listen for changes are told in turn. A server only needs to declare the capability; there is nothing to configure.

Bifrost cannot hear announcements on [per-call connections](by-subject/bifrost/mcp/bifrost-mcp-connections.md), which includes every per-user server and, by default, new http servers using none, headers or oauth. Those servers rely on the periodic sync. To get announcements from such a server, set [needs_session_stickiness](by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md) to true.

Runtime updates also run on a periodic tool sync per client. The cadence is the per-client tool_sync_interval (minutes on the API; 0 or unset inherits the global mcp_tool_sync_interval client setting, default 10 minutes). Server-level clients sync over their live connection; per-user clients (per_user_oauth, per_user_headers) hold no persistent connection, so the syncer uses the retained admin discovery credential for a one-shot connect, tools/list, disconnect cycle (see [Per-User OAuth](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md) and [Per-User Headers](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers.md)). A failed sync keeps the existing tool set and retries on the next cycle.

## Dynamic Tool Discovery (cont. 1)

Every discovered tool list — from the initial connect and from every periodic sync — persists to the database, so a restart doesn't lose anything a running instance had already discovered. Persistence is skipped when a sync's result is byte-identical to what's already stored, so an unchanged tick doesn't cause a write.

The periodic sync is not the only way to pick up a change. POST /api/mcp/client/{id}/refresh-tools re-discovers a single client's tools immediately, which is what to reach for after adding or removing a tool on an upstream server rather than waiting out the interval. It applies to every client type — including per-user and other per-call clients, for which it is the only on-demand refresh path — and its result persists and re-syncs the served registry exactly like a periodic tick. See [Manual Tool Refresh](by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md).
