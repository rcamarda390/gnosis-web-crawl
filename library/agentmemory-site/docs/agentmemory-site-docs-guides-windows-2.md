---
title: "Windows setup: Manual setup: Claude Code"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/guides/windows.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Windows setup: Manual setup: Claude Code."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-windows.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-windows-3.md
---

# Windows setup

> Source: https://www.agent-memory.dev/docs/guides/windows.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Windows setup: Manual setup: Claude Code.

## Manual setup: Claude Code

MCP server. Add this entry to %USERPROFILE%\.claude.json. It is the entry connect claude-code writes:

```json %USERPROFILE%.claude.json theme={"dark"}
{
  "mcpServers": {
    "agentmemory": {
      "command": "npx",
      "args": ["-y", "@agentmemory/mcp"],
      "env": {
        "AGENTMEMORY_URL": "${AGENTMEMORY_URL:-http://localhost:3111}",
        "AGENTMEMORY_SECRET": "${AGENTMEMORY_SECRET:-}",
        "AGENTMEMORY_TOOLS": "${AGENTMEMORY_TOOLS:-all}"
      }
    }
  }
}
```

Hooks. The hook scripts are in the plugin\scripts folder of the installed package. Find the package folder:

```powershell theme={"dark"}
npm root -g
```

The plugin folder is <that path>\@agentmemory\agentmemory\plugin. Open the bundled manifest plugin\hooks\hooks.json. Copy its hooks object into the top-level hooks field of %USERPROFILE%\.claude\settings.json (or settings.json in CLAUDE_CONFIG_DIR when you set it). Replace each ${CLAUDE_PLUGIN_ROOT} with the absolute plugin folder. This is what --with-hooks does.

A part of the result, for a user name with a space:

```json %USERPROFILE%.claude\settings.json theme={"dark"}
{
  "hooks": {
    "SessionStart": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "node",
            "args": ["C:\\Users\\Jane Doe\\AppData\\Roaming\\npm\\node_modules\\@agentmemory\\agentmemory\\plugin\\scripts\\session-start.mjs"]
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "node",
            "args": ["C:\\Users\\Jane Doe\\AppData\\Roaming\\npm\\node_modules\\@agentmemory\\agentmemory\\plugin\\scripts\\post-tool-use.mjs"]
          }
        ]
      }
    ]
  }
}
```

The Claude Code manifest gives the script path as a separate args item, so a space in the path needs no extra quotes. In JSON, write each backslash as \\. Copy all 12 events from the manifest, not only these two. Keep the matcher on PreToolUse.

## Manual setup: Codex

MCP server. Add this block to %USERPROFILE%\.codex\config.toml:

```toml %USERPROFILE%.codex\config.toml theme={"dark"}
[mcp_servers.agentmemory]
command = "npx"
args = ["-y", "@agentmemory/mcp"]

[mcp_servers.agentmemory.env]
AGENTMEMORY_URL = "http://localhost:3111"
```

Hooks. The Codex plugin ships its own hooks; see [Codex](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-codex.md). If you need the global copy, start from plugin\hooks\hooks.codex.json and write it to %USERPROFILE%\.codex\hooks.json. This manifest puts the whole command in one string, so the script path must stay inside escaped double quotes:

```json %USERPROFILE%.codex\hooks.json theme={"dark"}
{
  "hooks": {
    "PostToolUse": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "node \"C:\\Users\\Jane Doe\\AppData\\Roaming\\npm\\node_modules\\@agentmemory\\agentmemory\\plugin\\scripts\\post-tool-use.mjs\""
          }
        ]
      }
    ]
  }
}
```

Without the quotes, a space in the user name splits the path and the hook fails. Copy all six events from the manifest. Then launch codex once and trust the hooks.
