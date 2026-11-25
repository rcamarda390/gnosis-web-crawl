---
title: "Gnosis MCP — Installation Guide: Step 4: Connect to Your Editor"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/llms-install.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Gnosis MCP — Installation Guide: Step 4: Connect to Your Editor."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-llms-install.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-llms-install-4.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-llms-install-6.md
---

# Gnosis MCP — Installation Guide

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/llms-install.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Gnosis MCP — Installation Guide: Step 4: Connect to Your Editor.

## Step 4: Connect to Your Editor

Add the MCP server config to your editor so your AI agent can search your docs.

Claude Code — add to .mcp.json at your project root:

```json
{
  "mcpServers": {
    "docs": {
      "command": "gnosis-mcp",
      "args": ["serve"]
    }
  }
}
```

Claude Desktop — add to claude_desktop_config.json (~/Library/Application Support/Claude/ on macOS, %APPDATA%\Claude\ on Windows), then restart Claude Desktop:

```json
{
  "mcpServers": {
    "docs": {
      "command": "gnosis-mcp",
      "args": ["serve"]
    }
  }
}
```

Cursor — add to .cursor/mcp.json:

```json
{
  "mcpServers": {
    "docs": {
      "command": "gnosis-mcp",
      "args": ["serve"]
    }
  }
}
```

Windsurf — add to ~/.codeium/windsurf/mcp_config.json:

```json
{
  "mcpServers": {
    "docs": {
      "command": "gnosis-mcp",
      "args": ["serve"]
    }
  }
}
```

VS Code (GitHub Copilot) — add to .vscode/mcp.json in your workspace:

```json
{
  "servers": {
    "docs": {
      "command": "gnosis-mcp",
      "args": ["serve"]
    }
  }
}
```

Also discoverable via VS Code MCP gallery — search @mcp gnosis in Extensions view.

Zed — add to your settings.json (zed: open settings file). Zed's key is context_servers, not mcpServers:

```json
{
  "context_servers": {
    "gnosis": {
      "command": "gnosis-mcp",
      "args": ["serve"]
    }
  }
}
```

Check the status dot under Settings → AI → MCP Servers — green means the server is active.

opencode — add to opencode.json in your project root (or ~/.config/opencode/opencode.json for every project). opencode's key is mcp, and the command is an array:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "gnosis": {
      "type": "local",
      "command": ["gnosis-mcp", "serve"],
      "enabled": true
    }
  }
}
```

JetBrains (IntelliJ, PyCharm, WebStorm) — go to Settings > Tools > AI Assistant > MCP Servers, click +, set command to gnosis-mcp and arguments to serve.

## Step 4: Connect to Your Editor (cont. 1)

Cline — open the Cline MCP settings panel and add the same server config.

For PostgreSQL, add an env block to any of the above (Zed takes the same env key; opencode calls it environment):

```json
{
  "mcpServers": {
    "docs": {
      "command": "gnosis-mcp",
      "args": ["serve"],
      "env": {
        "GNOSIS_MCP_DATABASE_URL": "postgresql://user:pass@localhost:5432/mydb"
      }
    }
  }
}
```

## Optional: Enable Write Mode

By default a read-only client sees six tools — search_docs, get_doc, get_related,
search_git_history, get_context, get_graph_stats. To let your AI agent create, update, and
delete docs, set GNOSIS_MCP_WRITABLE=true, which adds the other three (upsert_doc, delete_doc,
update_metadata) to tools/list:

```json
{
  "mcpServers": {
    "docs": {
      "command": "gnosis-mcp",
      "args": ["serve"],
      "env": {
        "GNOSIS_MCP_WRITABLE": "true"
      }
    }
  }
}
```
