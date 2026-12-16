---
title: "AgentMemory for Cortex Code"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/cortex-code.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Cortex Code."
relates_to:
---

# AgentMemory for Cortex Code

> Source: https://www.agent-memory.dev/agents/cortex-code.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Cortex Code.

Merge this entry into ~/.snowflake/cortex/mcp.json for Cortex Code CLI.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Cortex Code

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

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory -a cortex
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-cortex-code.md) · [Client documentation](https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code-mcp) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
