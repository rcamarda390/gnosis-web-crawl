---
title: "Overview: Configuration"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview: Configuration."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-overview.md
---

# Overview

> Source: https://docs.getbifrost.ai/cli-agents/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview: Configuration.

## Configuration

> [!NOTE]
>
> OpenAI-compatible URL shape varies by client: tools such as Codex CLI need the API base to end with /v1 (e.g. https://your-gateway/openai/v1). Official OpenAI SDKs often take https://your-gateway/openai and add /v1 to request paths. Use the page for your agent to avoid 404s or wrong-host errors.

Agent integrations work with your existing Bifrost configuration. Ensure you have:

* Providers configured: See [Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) for setup details
* Optional: MCP tools: See [MCP Integration](by-subject/bifrost/mcp/bifrost-mcp-overview.md) to enhance agent capabilities

### Bifrost CLI authentication support

| Harness | Enterprise SSO agent token | Virtual key | Important caveat |
| - | - | - | - |
| Claude Code | Yes | Yes | Uses a refresh-aware temporary token helper |
| Codex CLI | Yes | Yes | Relaunch after token expiry; select arbitrary Bifrost models at launch |
| OpenCode | Yes | Yes | Relaunch after token expiry; Bifrost may supply the OpenCode system theme |
| Gemini CLI | Not currently | Yes | Requires a virtual key when gateway inference auth is enabled |

Enterprise browser SSO is user-scoped. Administrative commands still require a
scoped management API key. See the
[Bifrost CLI credential guide](by-subject/bifrost/quickstart/bifrost-quickstart-cli-getting-started.md).

## Monitoring Agent Traffic

All agent interactions are automatically logged and can be monitored at http://localhost:8080/logs. You can filter by provider, model, or search through conversation content to track your agents' performance.

Agent Monitoring

For complete monitoring capabilities, see [Built-in Observability](by-subject/bifrost/features/bifrost-features-observability-default.md).

## MCP Tools Integration

> [!NOTE]
>
> This feature is only available on v1.4.0-prerelease1 and above.

Bifrost exposes all configured MCP tools through a dedicated MCP server endpoint at /mcp. This allows external MCP clients (Claude Code, Cursor, and other MCP-compatible applications) to connect directly and access your tools.

### Connect Claude Code to Bifrost MCP

Add Bifrost as an MCP server to Claude Code:

```bash theme={null}
claude mcp add --transport http bifrost http://localhost:8080/mcp
```

Using Virtual Key Authentication:

If you have virtual key authentication enabled in Bifrost, connect using the JSON configuration format:

```bash theme={null}
claude mcp add-json bifrost '{"type":"http","url":"http://localhost:8080/mcp","headers":{"Authorization":"Bearer sk-bf-your-virtual-key"}}'
```

Replace sk-bf-your-virtual-key with your actual Bifrost virtual key.

Claude Code will only have access to the specific MCP tools permitted by the virtual key's configuration. To grant access to additional tools, verify or modify the virtual key's MCP tool permissions in the Bifrost dashboard.

### Supported Agents

You can connect any MCP-compatible client to Bifrost's MCP server:

* Claude Code - Add via claude mcp add command
* Cursor IDE - Configure in cursor settings
* Custom Applications - Any app implementing the MCP protocol

### Tool Access Control

Control which tools each client can access using Virtual Keys:

* Create a Virtual Key for each client/environment
* Configure which MCP servers and tools the key can access
* Bifrost automatically enforces these permissions

For complete setup instructions and tool filtering options, see [MCP Gateway](by-subject/bifrost/mcp/bifrost-mcp-overview.md).

## Next Steps

* [Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) - Configure AI providers for your agents
* [Governance](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) - Set usage limits and policies for your agents
* [Integrations](by-subject/bifrost/integrations/bifrost-integrations-what-is-an-integration.md) - Understand how Bifrost works with existing AI provider SDKs
