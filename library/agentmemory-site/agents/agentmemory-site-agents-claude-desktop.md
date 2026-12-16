---
title: "AgentMemory for Claude Desktop"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/claude-desktop.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Claude Desktop."
relates_to:
---

# AgentMemory for Claude Desktop

> Source: https://www.agent-memory.dev/agents/claude-desktop.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Claude Desktop.

Merge this MCP entry into claude_desktop_config.json, then fully quit and reopen Claude Desktop.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Claude Desktop

Merge this JSON at the root of your client’s configuration file. If mcpServers already exists, add only its agentmemory entry.

```
{
  "mcpServers": {
    "agentmemory": {
      "command": "npx",
      "args": ["-y", "@agentmemory/mcp"]
    }
  }
}
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-claude-desktop.md) · [Client documentation](https://claude.ai/download) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
