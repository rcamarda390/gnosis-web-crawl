---
title: "AgentMemory for LM Studio"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/lm-studio.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for LM Studio."
relates_to:
---

# AgentMemory for LM Studio

> Source: https://www.agent-memory.dev/agents/lm-studio.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for LM Studio.

Open the Program tab. Choose Install, then Edit mcp.json. Merge the server into mcpServers.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect LM Studio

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

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-lm-studio.md) · [Client documentation](https://lmstudio.ai/docs/app/mcp) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
