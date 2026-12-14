---
title: "Per-Caller Discovery: Seeing what callers have"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/per-caller-discovery.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Per-Caller Discovery: Seeing what callers have."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md
  - by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery-4.md
---

# Per-Caller Discovery

> Source: https://docs.getbifrost.ai/mcp/per-caller-discovery.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Per-Caller Discovery: Seeing what callers have.

## Seeing what callers have

On a server with Per-Caller Discovery on, the view sheet's Tools tab lists Tools Seen in Callers' Discoveries: every tool name found in at least one caller's discovery, with how many callers have it. Descriptions are not shown, since they can differ from one caller to another. On a Per-User OAuth or Per-User Headers server, the Callers tab lists its sessions.

MCP server view sheet, Tools tab, listing Tools Seen in Callers' Discoveries with Discovered by N callers under each tool name

Over the API, GET /api/mcp/clients returns the same: the server's tools are the names seen in callers' discoveries, and callers_by_tool maps each name to its caller count. callers_by_tool is left out until a caller has connected.

On the [MCP Sessions](by-subject/bifrost/mcp/bifrost-mcp-sessions.md) page, the Discovery column shows what was discovered with each session's credential and when, for example 3 tools · 1 prompt · 2 resources, discovered 4 min ago.

## Troubleshooting

### A caller only sees <server>-connect

Cause: the caller has no discovery for the server yet: they have not signed in, discovery failed at sign-in, or their discovery was deleted.

Fix: have the model call the connect tool, then follow the sign-in link it returns if there is one. On the next request, the caller has their tools.

### A caller sees none of the server's tools, not even the connect tool

Cause: one of these:

* the request carries no user or virtual-key identity, only x-bf-mcp-session-id, or none;
* the server is still pending_verification;
* the server allows no tools (tools_to_execute is empty);
* the request's client or tool list leaves the server out.

Fix: send a virtual key or sign in, complete the server's verification, and check the server's tool settings and the request's filters.

### A tool the upstream server added doesn't appear

Cause: the caller's discovery was made before the tool existed. There is no periodic sync.

Fix: for a Per-User OAuth or Per-User Headers caller, use Refresh tools on their session (see Keeping discoveries current). A Token Exchange caller has no session to refresh, so their discovery is made again only after it is deleted.

### reauthorize, verify-headers or verify-exchange returns 400

Cause: with Per-Caller Discovery on, a verified server keeps no admin credential to refresh or verify again.

Fix: nothing to repair. To pick up tools the upstream server added, see A tool the upstream server added doesn't appear.

## Next Steps

* [Per-User OAuth](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md): each user authenticates themselves
* [Per-User Headers](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers.md): each user submits their own header values
* [Token Exchange](by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange.md): each caller's identity token is exchanged automatically
* [MCP Sessions](by-subject/bifrost/mcp/bifrost-mcp-sessions.md): per-user credentials, their discoveries, and Refresh tools
