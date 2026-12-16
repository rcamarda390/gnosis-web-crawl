---
title: "AgentMemory for Deep Agents Code"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/deep-agents-code.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Deep Agents Code."
relates_to:
---

# AgentMemory for Deep Agents Code

> Source: https://www.agent-memory.dev/agents/deep-agents-code.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Deep Agents Code.

Merge this entry into ~/.deepagents/.mcp.json. Run /mcp in a new session to inspect the tools.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Deep Agents Code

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
npx skills add rohitg00/agentmemory -a deepagents
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-deep-agents-code.md) · [Client documentation](https://docs.langchain.com/oss/deepagents/code/mcp-tools) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
