---
title: "AgentMemory for Pochi"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/pochi.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Pochi."
relates_to:
---

# AgentMemory for Pochi

> Source: https://www.agent-memory.dev/agents/pochi.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Pochi.

Run “Pochi: Open MCP Server Settings” and merge the entry under mcp.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Pochi

Use agentmemory as the server name. Keep your existing servers.

```
{
  "mcp": {
    "agentmemory": {
      "command": "npx",
      "args": [
        "-y",
        "@agentmemory/mcp"
      ]
    }
  }
}
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory -a pochi
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-pochi.md) · [Client documentation](https://docs.getpochi.com/mcp/) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
