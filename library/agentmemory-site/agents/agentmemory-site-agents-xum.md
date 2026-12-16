---
title: "AgentMemory for Xum"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/xum.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Xum."
relates_to:
---

# AgentMemory for Xum

> Source: https://www.agent-memory.dev/agents/xum.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Xum.

In Settings, open MCP. Alternatively, merge this entry into ~/.xum/mcp.jsonc.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Xum

Use agentmemory as the server name. Keep your existing servers.

```
{
  "servers": {
    "agentmemory": "npx -y @agentmemory/mcp"
  }
}
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-xum.md) · [Client documentation](https://xum.cdr.dev/config/mcp-servers) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
