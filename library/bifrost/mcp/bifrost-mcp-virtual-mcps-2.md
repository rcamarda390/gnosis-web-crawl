---
title: "Virtual MCPs: Two ways to consume a Virtual MCP"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/virtual-mcps.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Virtual MCPs: Two ways to consume a Virtual MCP."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps.md
  - by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps-3.md
---

# Virtual MCPs

> Source: https://docs.getbifrost.ai/mcp/virtual-mcps.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Virtual MCPs: Two ways to consume a Virtual MCP.

## Two ways to consume a Virtual MCP

This is the most important mental model, because the two paths behave differently.

### Through the MCP Gateway (/mcp/<slug>)

Point an MCP client at http(s)://<host>/mcp/<slug>. The slug narrows the connection to exactly that one vMCP: tools/list returns only that vMCP's tools, even if the same virtual key has other vMCPs or direct MCP grants. The connecting client executes each tools/call itself.

The plain /mcp endpoint (no slug) is different: it exposes the whole-key union (all the key's vMCPs plus its direct MCP client grants), not a single vMCP.

### Through the LLM Gateway (/v1/chat/completions)

On a chat request, there is no slug selection. Every vMCP attached to the virtual key on the request has its tools folded into that key's tool union, and that union is what the model sees. A vMCP and a raw MCP grant are indistinguishable once folded. Auto-executable tools run server-side in the agent loop; others are returned to the caller to execute.

> [!NOTE]
>
> Same key, same vMCPs: the MCP gateway isolates per slug, while the LLM gateway always gives the whole union. Use [MCP tool filtering](by-subject/bifrost/features/bifrost-features-governance-mcp-tools.md) headers (x-bf-mcp-include-clients / x-bf-mcp-include-tools) to narrow the LLM path further; they can only narrow the key's grant, never widen it.

## Configuration

> [tab] Web UI
>
> ### Create
>
> 1. Navigate to Workspace -> Virtual MCPs, then click Create. A four-step wizard opens: General -> Tools -> Access -> Review.
>
> Virtual MCPs list page with create button
>
> 2. General - Enter a Name (required). Optionally set an Endpoint slug (leave blank to derive it from the name) and a Description, and toggle Enabled. The page you'll be served at is previewed as /mcp/<slug>.
>
> Virtual MCP wizard General step with name, slug, description
>
> 3. Tools - Add one or more MCP servers. For each, choose Allow All Tools (*) or pick a specific subset.
>
> Virtual MCP wizard Tools step selecting servers and tools
>
> 4. Access - Optionally stage one or more virtual keys to attach on creation.
>
> Virtual MCP wizard Access step assigning virtual keys
>
> 5. Review - Confirm the endpoint URL, per-server tool summary, and staged keys, then Create.
>
> ### Edit, toggle, delete
>
> * Open a row to edit it in a sheet with General / Tools / Access / Connect tabs. The Connect tab shows the full endpoint URL and how to point a client at it. The slug field is read-only here (immutable after creation).
> * The table's Enabled switch toggles serving without opening the sheet.
> * Delete is confirmed via dialog and warns that the vMCP stops being served at /mcp/<slug> and is removed from any virtual keys it's assigned to.
