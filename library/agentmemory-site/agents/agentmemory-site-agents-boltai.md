---
title: "AgentMemory for BoltAI"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/boltai.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for BoltAI."
relates_to:
---

# AgentMemory for BoltAI

> Source: https://www.agent-memory.dev/agents/boltai.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for BoltAI.

Add a local MCP server in BoltAI and import this configuration.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect BoltAI

Use agentmemory as the server name. Keep your existing servers.

```
{
  "mcpServers": {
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

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-boltai.md) · [Client documentation](https://help.boltai.com/help/articles/3595143-mcp-servers-and-connectors) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
