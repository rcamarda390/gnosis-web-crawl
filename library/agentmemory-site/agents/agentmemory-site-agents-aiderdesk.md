---
title: "AgentMemory for AiderDesk"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/aiderdesk.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for AiderDesk."
relates_to:
---

# AgentMemory for AiderDesk

> Source: https://www.agent-memory.dev/agents/aiderdesk.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for AiderDesk.

In Settings, open MCP Servers. Choose a project or Global, then select Add and paste the JSON.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect AiderDesk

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
npx skills add rohitg00/agentmemory -a aider-desk
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-aiderdesk.md) · [Client documentation](https://aiderdesk.dev/docs/agent-mode/mcp-servers) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
