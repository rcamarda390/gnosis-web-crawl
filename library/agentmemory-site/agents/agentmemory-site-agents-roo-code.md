---
title: "AgentMemory for Roo Code"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/roo-code.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Roo Code."
relates_to:
---

# AgentMemory for Roo Code

> Source: https://www.agent-memory.dev/agents/roo-code.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Roo Code.

Open MCP Servers in Roo Code and merge this entry into the existing MCP configuration.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Roo Code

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

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-roo-code.md) · [Client documentation](https://github.com/RooCodeInc/Roo-Code) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
