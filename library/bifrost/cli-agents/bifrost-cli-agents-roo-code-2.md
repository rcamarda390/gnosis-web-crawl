---
title: "Roo Code: MCP Server Integration"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/roo-code.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Roo Code: MCP Server Integration."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-roo-code.md
---

# Roo Code

> Source: https://docs.getbifrost.ai/cli-agents/roo-code.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Roo Code: MCP Server Integration.

## MCP Server Integration

Roo Code supports MCP (Model Context Protocol). You can connect it to Bifrost's MCP server to access all tools configured in Bifrost. See [MCP Gateway](https://docs.getbifrost.ai/mcp/overview.md#bifrost-as-an-mcp-gateway) for setup instructions.

## Observability

All Roo Code traffic through Bifrost is logged. Monitor it at http://localhost:8080/logs - filter by provider, model, or search through conversation content to track usage.

## Next Steps

* [Provider Configuration](https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md) - Configure AI providers in Bifrost
* [Virtual Keys](https://docs.getbifrost.ai/features/governance/virtual-keys.md) - Set up usage limits and access control
