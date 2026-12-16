---
title: "GitHub Copilot CLI"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/copilot-cli.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use GitHub Copilot CLI."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-copilot-cli-2.md
---

# GitHub Copilot CLI

> Source: https://www.agent-memory.dev/docs/integrations/copilot-cli.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use GitHub Copilot CLI.

> MCP wiring plus an 11-event plugin for the CLI, and manual setup for VS Code

## Setup

1. Start agentmemory

```bash theme={"dark"}
npx @agentmemory/agentmemory
```

2. Wire MCP, or install the full plugin

```bash theme={"dark"}
# MCP-only wiring
npx @agentmemory/agentmemory connect copilot-cli

# Alternatively, full hooks/skills plugin from the GitHub subdir
copilot plugin install rohitg00/agentmemory:plugin
```

connect copilot-cli detects ~/.copilot/ (or $COPILOT_HOME when set), backs up mcp-config.json, merges the entry, and verifies it after writing. This is the only connect adapter that runs on Windows; every other adapter requires manual setup there. The plugin gives the full 11-event hook and skill experience on top; install either or both.

3. Restart Copilot

Copilot picks up MCP servers on next launch or after running /mcp inside a session.

4. Verify

```bash theme={"dark"}
curl -H "Authorization: Bearer $(cat ~/.agentmemory/secret)" http://localhost:3111/agentmemory/health
```

Run one prompt and check the Sessions tab at http://localhost:3113.

## What connect writes

The Copilot entry extends the standard block with type and a tools allowlist:

```json ~/.copilot/mcp-config.json theme={"dark"}
{
  "mcpServers": {
    "agentmemory": {
      "type": "local",
      "command": "npx",
      "args": ["-y", "@agentmemory/mcp"],
      "env": {
        "AGENTMEMORY_URL": "${AGENTMEMORY_URL:-http://localhost:3111}",
        "AGENTMEMORY_SECRET": "${AGENTMEMORY_SECRET:-}",
        "AGENTMEMORY_TOOLS": "${AGENTMEMORY_TOOLS:-all}"
      },
      "tools": ["*"]
    }
  }
}
```

On Windows the adapter writes cmd.exe with ["/d", "/s", "/c", "npx", "-y", "@agentmemory/mcp"] as the command, since Copilot spawns the server without a shell.

connect also writes a memory-usage guideline block into ~/.copilot/copilot-instructions.md so the agent calls memory_recall and memory_save on its own. Skip with --no-guidelines.

## Capture model

MCP wiring exposes the daemon's [enabled tools](by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools.md) but does not capture sessions automatically. The plugin adds capture: the bundled hooks.copilot.json manifest registers 11 events in Copilot's camelCase scheme, sessionStart, userPromptSubmitted, preToolUse, postToolUse, postToolUseFailure, preCompact, agentStop, sessionEnd, subagentStart, subagentStop, and notification, each posting to the REST API on 3111.

## VS Code: local agent sessions

agentmemory connect copilot-cli and the plugin above configure the standalone Copilot CLI only; neither touches VS Code. VS Code currently needs manual MCP and hook configuration for local agent sessions (remote Agent Host sessions have their own hook environment).

Find your global package directory with npm root -g and use <that path>/@agentmemory/agentmemory wherever /ABSOLUTE/PACKAGE appears below (a source checkout uses the checkout directory after building it; on Windows use forward slashes in JSON paths or escape backslashes).

Merge this entry into .vscode/mcp.json, preserving any existing servers; VS Code uses servers as the top-level key:

```json .vscode/mcp.json theme={"dark"}
{
  "servers": {
    "agentmemory": {
      "type": "stdio",
      "command": "node",
      "args": ["/ABSOLUTE/PACKAGE/plugin/scripts/plugin-bridge.mjs"]
    }
  }
}
```

For automatic capture, create .github/hooks/agentmemory.json in the workspace:

```json .github/hooks/agentmemory.json theme={"dark"}
{
  "hooks": {
    "SessionStart": [
      { "type": "command", "command": "node \"/ABSOLUTE/PACKAGE/plugin/scripts/session-start.mjs\"" }
    ],
    "UserPromptSubmit": [
      { "type": "command", "command": "node \"/ABSOLUTE/PACKAGE/plugin/scripts/prompt-submit.mjs\"" }
    ],
    "PostToolUse": [
      { "type": "command", "command": "node \"/ABSOLUTE/PACKAGE/plugin/scripts/post-tool-use.mjs\"" }
    ],
    "Stop": [
      { "type": "command", "command": "node \"/ABSOLUTE/PACKAGE/plugin/scripts/stop.mjs\"" }
    ]
  }
}
```
