---
title: "GitHub Copilot: Adding MCP Servers via Bifrost"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/github-copilot.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use GitHub Copilot: Adding MCP Servers via Bifrost."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-github-copilot.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-github-copilot-2.md
---

# GitHub Copilot

> Source: https://docs.getbifrost.ai/cli-agents/github-copilot.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitHub Copilot: Adding MCP Servers via Bifrost.

## Adding MCP Servers via Bifrost

> [!NOTE]
>
> This feature is only available on v1.4.0-prerelease1 and above.

Bifrost exposes every MCP tool you've configured through a single aggregated MCP server endpoint at /mcp. Instead of wiring each individual MCP server into Copilot, connect Copilot to Bifrost once and it gets every tool Bifrost has access to - with virtual keys controlling which tools each client is allowed to see.

## GitHub Copilot CLI

Add Bifrost with copilot mcp add.

Header auth (headers or both mode) - send a virtual key as a Bearer token or under x-bf-vk header:

```bash theme={null}
copilot mcp add --transport http \
  --header "x-bf-vk: <BIFROST_VIRTUAL_KEY>" \
  bifrost http://localhost:8080/mcp
```

OAuth (oauth or both mode) - omit --header entirely:

```bash theme={null}
copilot mcp add --transport http bifrost http://localhost:8080/mcp
```

This writes the server into ~/.copilot/mcp-config.json, which you can also edit directly:

```json theme={null}
{
  "mcpServers": {
    "bifrost": {
      "type": "http",
      "url": "http://localhost:8080/mcp",
      "headers": {
        "x-bf-vk": "<BIFROST_VIRTUAL_KEY>"
      },
      "tools": ["*"]
    }
  }
}
```

Replace <BIFROST_VIRTUAL_KEY> with your actual Bifrost virtual key, or drop the headers block entirely for OAuth. Copilot CLI will only have access to the MCP tools permitted by that key's configuration.

## GitHub Copilot Chat (VS Code Extension)

Add Bifrost to .vscode/mcp.json (to share with your team via version control) or your user MCP config (Command Palette → MCP: Open User Configuration, for a personal connection).

Header auth (headers or both mode) - send a virtual key as a Bearer token or under x-bf-vk header:

```json theme={null}
{
  "servers": {
    "bifrost": {
      "type": "http",
      "url": "http://localhost:8080/mcp",
      "headers": {
        "x-bf-vk": "<BIFROST_VIRTUAL_KEY>"
      }
    }
  }
}
```

OAuth (oauth or both mode) - omit headers entirely.

```json theme={null}
{
  "servers": {
    "bifrost": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

Save the file and click Start next to the bifrost entry, then switch Copilot Chat to Agent mode. Click the tools icon (Configure your MCP server) at the bottom of the chat window to see Bifrost's tools listed and available to the agent.

## GitHub Copilot App

Header auth (headers or both mode) - send a virtual key as a Bearer token or under x-bf-vk header:

1. Open Settings → MCP Servers → Add Server.
2. Set Type to HTTP, URL to http://localhost:8080/mcp, and add an x-bf-vk: <BIFROST_VIRTUAL_KEY> header.
3. Save. Bifrost's tools become available to agent sessions in the app.

OAuth (oauth or both mode) - leave the headers section empty:

1. Open Settings → MCP Servers → Add Server.
2. Set Type to HTTP, URL to http://localhost:8080/mcp, and add no headers.
3. Save. The app opens a browser consent page against Bifrost on first connect.

> [!NOTE]
>
> The MCP settings screen is newer than BYOK support and menu labels may differ slightly by app version. If you don't see MCP Servers in Settings, update to the latest release.

## Tool Access Control

Control which tools each Copilot surface can see using [Virtual Keys](https://docs.getbifrost.ai/features/governance/virtual-keys.md):

* Create a separate virtual key per surface (or per user/team)
* Configure which MCP servers and tools that key can access in the Bifrost dashboard
* Bifrost enforces these permissions automatically on every /mcp request

For complete setup instructions and tool filtering options, see [MCP Gateway](https://docs.getbifrost.ai/mcp/overview.md#bifrost-as-an-mcp-gateway).

## Next Steps

* [Provider Configuration](https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md) - Configure AI providers in Bifrost
* [Virtual Keys](https://docs.getbifrost.ai/features/governance/virtual-keys.md) - Set up usage limits and access control
* [MCP Gateway](https://docs.getbifrost.ai/mcp/overview.md#bifrost-as-an-mcp-gateway) - Full MCP server setup and tool filtering
