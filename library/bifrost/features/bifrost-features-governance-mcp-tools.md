---
title: "MCP Tool Filtering"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/mcp-tools.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MCP Tool Filtering."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-mcp-tools-2.md
---

# MCP Tool Filtering

> Source: https://docs.getbifrost.ai/features/governance/mcp-tools.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MCP Tool Filtering.

> Control which MCP tools are available for each Virtual Key.

## Overview

MCP Tool Filtering allows you to control which tools are available to AI models on a per-request basis using Virtual Keys (VKs). By configuring a VirtualKey, you can create a strict allow-list of MCP clients and tools, ensuring that only approved tools can be executed.

Make sure you have at least one MCP client set up. Read more about it [here](by-subject/bifrost/mcp/bifrost-mcp-overview.md).

> [!NOTE]
>
> To bundle tools from one or more MCP servers into a single addressable endpoint served at /mcp/<slug>, see [Virtual MCPs](by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps.md). The per-key allow-list described here also applies to the tools a Virtual MCP exposes.

## How It Works

The filtering logic is determined by the Virtual Key's configuration:

1. No MCP Configuration on Virtual Key (Default)
   * If a Virtual Key has no specific MCP configurations, no MCP tools are available (deny-by-default), except from clients marked Allow by Default in their MCP client settings.
   * You must explicitly add MCP client configurations to allow other tools.

2. With MCP Configuration on Virtual Key
   * When you configure MCP clients on a Virtual Key, its settings take full precedence.
   * Bifrost automatically generates an x-bf-mcp-include-tools header based on your VK configuration (unless disable_auto_tool_inject is enabled or the caller already sent the header). This acts as a strict allow-list for the request.
   * If the caller already includes an x-bf-mcp-include-tools header, auto-injection is skipped and the header is narrowed to the VK allow-list instead: entries the key does not allow are dropped, so the header can only narrow, never widen. The allow-list is enforced again at MCP tool execution time.

For each MCP client associated with a Virtual Key, you can specify the allowed tools:

* Select specific tools: Only the chosen tools from that client will be available.
* Use * wildcard: All available tools from that client will be permitted.
* Leave tool list empty: All tools from that client will be blocked.
* Do not configure a client: All tools from that client will be blocked, unless the client is marked Allow by Default, in which case all of its tools are permitted to every key that does not configure it.

> [!NOTE]
>
> Inactive or [expired](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) Virtual Keys are rejected at MCP tool execution time with a 403, regardless of their tool configuration.

## Disabled MCP clients

A Virtual Key's allow-list does not enable an MCP client. If the client is disabled, Bifrost does not connect to it and offers none of its tools, even if the key lists them or uses *. The key's settings stay as they are, and the tools come back when the client is enabled.

Each entry in mcp_configs shows the client's disabled value on its mcp_client object, so you can see why a tool is missing:

```json theme={null}
{
  "mcp_configs": [
    {
      "mcp_client_id": 3,
      "tools_to_execute": ["*"],
      "mcp_client": { "name": "billing-client", "disabled": true }
    }
  ]
}
```

The flag is set on the MCP client, not the key. Use the Disabled switch in the client's settings, or disabled on PUT /api/mcp/client/{id}.
