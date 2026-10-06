---
title: "Overview: Monitoring Agent Traffic"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview: Monitoring Agent Traffic."
relates_to: ["bifrost-cli-agents-overview"]
---

# Overview

> Source: https://docs.getbifrost.ai/cli-agents/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview: Monitoring Agent Traffic.

## Monitoring Agent Traffic

All agent interactions are automatically logged and can be monitored at `http://localhost:8080/logs`. You can filter by provider, model, or search through conversation content to track your agents' performance.

<img src="https://mintcdn.com/bifrost/FIVhhIUMerbtYQ0u/media/ui-live-log-stream.gif?s=9a48141da59d5c357498fa35a62f4b16" alt="Agent Monitoring" width="1572" height="1080" data-path="media/ui-live-log-stream.gif" />

For complete monitoring capabilities, see [Built-in Observability](/features/observability/default).

## MCP Tools Integration

<Note>
  This feature is only available on `v1.4.0-prerelease1` and above.
</Note>

Bifrost exposes all configured MCP tools through a dedicated MCP server endpoint at `/mcp`. This allows external MCP clients (Claude Code, Cursor, and other MCP-compatible applications) to connect directly and access your tools.

### Connect Claude Code to Bifrost MCP

Add Bifrost as an MCP server to Claude Code:

```bash theme={null}
claude mcp add --transport http bifrost http://localhost:8080/mcp
```

**Using Virtual Key Authentication:**

If you have virtual key authentication enabled in Bifrost, connect using the JSON configuration format:

```bash theme={null}
claude mcp add-json bifrost '{"type":"http","url":"http://localhost:8080/mcp","headers":{"Authorization":"Bearer bf-virtual-key"}}'
```

Replace `bf-virtual-key` with your actual Bifrost virtual key.

Claude Code will only have access to the specific MCP tools permitted by the virtual key's configuration. To grant access to additional tools, verify or modify the virtual key's MCP tool permissions in the Bifrost dashboard.

### Supported Agents

You can connect any MCP-compatible client to Bifrost's MCP server:

* **Claude Code** - Add via `claude mcp add` command
* **Cursor IDE** - Configure in cursor settings
* **Custom Applications** - Any app implementing the MCP protocol

### Tool Access Control

Control which tools each client can access using Virtual Keys:

* Create a Virtual Key for each client/environment
* Configure which MCP servers and tools the key can access
* Bifrost automatically enforces these permissions

For complete setup instructions and tool filtering options, see [MCP Gateway](/mcp/overview#bifrost-as-an-mcp-gateway).

## Next Steps

* **[Provider Configuration](/quickstart/gateway/provider-configuration)** - Configure AI providers for your agents
* **[Governance](/features/governance/virtual-keys)** - Set usage limits and policies for your agents
* **[Integrations](/integrations/what-is-an-integration)** - Understand how Bifrost works with existing AI provider SDKs

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
