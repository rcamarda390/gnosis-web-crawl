---
title: "AgentMemory for AstrBot"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/astrbot.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for AstrBot."
relates_to:
---

# AgentMemory for AstrBot

> Source: https://www.agent-memory.dev/agents/astrbot.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for AstrBot.

In Extensions, add an MCP server using stdio. Enter npx as the command, then add -y and @agentmemory/mcp as separate arguments.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect AstrBot

Use agentmemory as the server name. Keep your existing servers.

```
npx -y @agentmemory/mcp
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory -a astrbot
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-astrbot.md) · [Client documentation](https://docs.astrbot.app/en/use/mcp.html) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
