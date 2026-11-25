---
title: "3commas-api mcp--connections"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/connections
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--connections."
relates_to:
---

# 3commas-api mcp--connections

> Source: https://trade.3commas.io/docs/mcp/connections · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--connections.

Learn how to connect your AI tool to 3Commas using MCP.

This guide walks you through connecting your AI tool to 3Commas using the Model Context Protocol (MCP).
Once connected, your tool can open and close trades, read the information on the API connections that you currently have.
Get the statistics from the trading history.

API and MCP Permissions

When creating or editing an API key for MCP, you can define API key permissions to limit MCP’s access to your account.

JSON configuration code

When you create an API key, you can find the JSON configuration code in the MCP tab.

## Connection Examples

* Cursor* VS Code (GitHub Copilot)* Windsurf* Antigravity* JSON configuration

1. Open Cursor Settings → Tools & MCP → Add custom MCP server.
2. Paste the following configuration:

```
{
  "mcpServers": {
    "3commas": {
      "url": "https://trade.3commas.io:2083/mcp",
      "headers": {
        "X-API-Key": "Your API key here",
        "X-Secret-Key": "Your Secret key here"
      }
    }
  }
}
```

3. Save and restart Cursor.

1. Create a .vscode/mcp.json file in your workspace.
2. Paste the following configuration:

```
{
  "servers": {
    "3commas": {
      "type": "http",
      "url": "https://trade.3commas.io:2083/mcp",
      "headers": {
        "X-API-Key": "Your API key here",
        "X-Secret-Key": "Your Secret key here"
      }
    }
  }
}
```

3. Start your MCP server.

```
Output example:
--------------------------------------------
2026-04-07 12:12:57.847 [info] Starting server 3commas
2026-04-07 12:12:57.848 [info] Connection state: Starting
2026-04-07 12:12:57.848 [info] Starting server from LocalProcess extension host
2026-04-07 12:12:57.848 [info] Connection state: Running
2026-04-07 12:12:58.139 [info] Discovered 14 tools
```

4. Open the Command Palette (*Cmd+Shift+P* or *Ctrl+Shift+P*) and run MCP: List Servers

1. Open Windsurf Settings → search for MCP
2. Click View raw config to open mcp_config.json
3. Add the 3Commas server configuration:

```
{
  "mcpServers": {
    "3commas": {
      "serverUrl": "https://trade.3commas.io:2083/mcp",
      "headers": {
        "X-API-Key": "Your API key here",
        "X-Secret-Key": "Your Secret key here"
      }
    }
  }
}
```

4. Save and restart Windsurf.

1. Follow the Antigravity instructions for connecting custom MCP servers and add the following to your mcp_config.json:

```
{
  "3commas": {
    "url": "https://trade.3commas.io:2083/mcp",
    "headers": {
      "X-API-Key": "Your API key here",
      "X-Secret-Key": "Your Secret key here"
    }
  }
}
```

2. Save the configuration.

## Connection Examples (cont. 1)

1. Most MCP clients accept a JSON configuration. Use the appropriate format for your tool:

```
{
  "3commas": {
    "url": "https://trade.3commas.io:2083/mcp",
    "headers": {
      "X-API-Key": "Your API key here",
      "X-Secret-Key": "Your Secret key here"
    }
  }
}
```

* Connection Examples
