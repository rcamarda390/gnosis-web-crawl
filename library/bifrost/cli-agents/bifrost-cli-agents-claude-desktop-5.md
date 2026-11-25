---
title: "Claude Desktop: MCP Integration (Chat Tab)"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-desktop.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Claude Desktop: MCP Integration (Chat Tab)."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-desktop.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-desktop-4.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-desktop-6.md
---

# Claude Desktop

> Source: https://docs.getbifrost.ai/cli-agents/claude-desktop.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Claude Desktop: MCP Integration (Chat Tab).

## MCP Integration (Chat Tab)

The Chat tab supports MCP servers configured in claude_desktop_config.json. Connect to Bifrost's MCP endpoint to give the Chat tab access to all your aggregated MCP tools:

Config file locations:

* macOS: ~/Library/Application Support/Claude/claude_desktop_config.json
* Windows: %APPDATA%\Claude\claude_desktop_config.json

```json theme={null}
{
  "mcpServers": {
    "bifrost": {
      "url": "http://localhost:8080/mcp",
      "headers": {
        "Authorization": "Bearer your-bifrost-virtual-key"
      }
    }
  }
}
```

> [!NOTE]
>
> MCP servers in claude_desktop_config.json are for the Chat tab only. For MCP in the Code tab, configure servers in ~/.claude.json or your project's .mcp.json file. See [MCP Gateway](https://docs.getbifrost.ai/mcp/overview.md#bifrost-as-an-mcp-gateway) for full setup details.

## Behind a VPN or Private Network (MCPB)

The mcpServers config above only works if Claude Desktop's connector infrastructure can reach your Bifrost host directly. If Bifrost's /mcp endpoint is only reachable from inside a VPN or private network, a direct connection won't work - Claude Desktop's remote connectors are proxied through Anthropic's server-side infrastructure, which has no route into your private network.

The fix is to package a local proxy as an [MCPB (MCP Bundle)](https://claude.com/docs/connectors/building/mcpb) extension. Unlike remote connectors, an MCPB runs locally on your machine via stdio, so it has the same network access as any other process on your laptop - including your VPN. It bridges Claude Desktop to Bifrost's MCP endpoint using [mcp-remote](https://www.npmjs.com/package/mcp-remote) as a stdio-to-HTTP proxy, handling the OAuth login and token refresh against Bifrost for you.

1. Install the MCPB CLI:

```bash theme={null}
npm install -g @anthropic-ai/mcpb
```

2. Create a project which includes a manifest.json describing the extension and a package.json pulling in mcp-remote:

## Behind a VPN or Private Network (MCPB) (cont. 1)

```json manifest.json theme={null}
{
  "manifest_version": "0.3",
  "name": "bifrost-mcp",
  "display_name": "Bifrost MCP",
  "version": "1.0.0",
  "description": "Connects Claude Desktop to a VPN-only Bifrost MCP server over a local proxy.",
  "author": { "name": "Your Name" },
  "server": {
    "type": "node",
    "entry_point": "node_modules/mcp-remote/dist/proxy.js",
    "mcp_config": {
      "command": "node",
      "args": [
        "${__dirname}/node_modules/mcp-remote/dist/proxy.js",
        "${user_config.server_url}",
        "3335"
      ]
    }
  },
  "compatibility": {
    "platforms": ["darwin", "win32"],
    "runtimes": { "node": ">=18.0.0" }
  },
  "user_config": {
    "server_url": {
      "type": "string",
      "title": "Bifrost MCP URL",
      "description": "The Streamable HTTP MCP endpoint of your Bifrost instance. Must use HTTPS.",
      "default": "<BIFROST_BASE_URL>/mcp",
      "required": true
    }
  }
}
```

```json package.json theme={null}
{
  "name": "bifrost-mcpb",
  "version": "1.0.0",
  "private": true,
  "dependencies": {
    "mcp-remote": "0.1.38"
  }
}
```

> [!NOTE]
>
> mcp-remote refuses to connect to any non-HTTPS, non-local URL unless you explicitly opt out.
>
> If your Bifrost deployment is only reachable over plain http:// (e.g. a trusted, network-isolated VPN segment) and you still need to point at it, add --allow-http to mcp_config.args in manifest.json:
>
> ```json theme={null}
> "args": [
>   "${__dirname}/node_modules/mcp-remote/dist/proxy.js",
>   "${user_config.server_url}",
>   "3335",
>   "--allow-http"
> ]
> ```

3. Install dependencies and pack:

```bash theme={null}
npm install --omit=dev
npx @anthropic-ai/mcpb pack .
```

This produces a bifrost-mcp.mcpb file - a single portable archive.
