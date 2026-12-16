---
title: "AgentMemory for IBM Bob"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/ibm-bob.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for IBM Bob."
relates_to:
---

# AgentMemory for IBM Bob

> Source: https://www.agent-memory.dev/agents/ibm-bob.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for IBM Bob.

Merge this entry into ~/.bob/settings/mcp.json for Bob Shell.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect IBM Bob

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
npx skills add rohitg00/agentmemory -a bob
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-ibm-bob.md) · [Client documentation](https://bob.ibm.com/docs/shell/configuration/mcp/mcp-bobshell) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
