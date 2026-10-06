---
title: "MCP Tool Filtering"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/mcp-tools.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use MCP Tool Filtering."
relates_to: ["bifrost-features-governance-mcp-tools-2"]
---

# MCP Tool Filtering

> Source: https://docs.getbifrost.ai/features/governance/mcp-tools.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use MCP Tool Filtering.

> Control which MCP tools are available for each Virtual Key.

## Overview

MCP Tool Filtering allows you to control which tools are available to AI models on a per-request basis using Virtual Keys (VKs). By configuring a VirtualKey, you can create a strict allow-list of MCP clients and tools, ensuring that only approved tools can be executed.

Make sure you have at least one MCP client set up. Read more about it [here](../../mcp/overview).

<Note>
  To bundle tools from one or more MCP servers into a single addressable endpoint served at `/mcp/<slug>`, see [Virtual MCPs](/mcp/virtual-mcps). The per-key allow-list described here also applies to the tools a Virtual MCP exposes.
</Note>

## How It Works

The filtering logic is determined by the Virtual Key's configuration:

1. **No MCP Configuration on Virtual Key (Default)**
   * If a Virtual Key has no specific MCP configurations, **no MCP tools are available** (deny-by-default), except from clients marked **Allow by Default** in their MCP client settings.
   * You must explicitly add MCP client configurations to allow other tools.

2. **With MCP Configuration on Virtual Key**
   * When you configure MCP clients on a Virtual Key, its settings take full precedence.
   * Bifrost automatically generates an `x-bf-mcp-include-tools` header based on your VK configuration (unless `disable_auto_tool_inject` is enabled or the caller already sent the header). This acts as a strict allow-list for the request.
   * If the caller already includes an `x-bf-mcp-include-tools` header, auto-injection is skipped and the header is narrowed to the VK allow-list instead: entries the key does not allow are dropped, so the header can only narrow, never widen. The allow-list is enforced again at MCP tool execution time.

For each MCP client associated with a Virtual Key, you can specify the allowed tools:

* **Select specific tools**: Only the chosen tools from that client will be available.
* **Use `*` wildcard**: All available tools from that client will be permitted.
* **Leave tool list empty**: All tools from that client will be **blocked**.
* **Do not configure a client**: All tools from that client will be **blocked**, unless the client is marked **Allow by Default**, in which case all of its tools are permitted to every key that does not configure it.

<Note>
  Inactive or [expired](./virtual-keys#key-expiry) Virtual Keys are rejected at MCP tool execution time with a `403`, regardless of their tool configuration.
</Note>
