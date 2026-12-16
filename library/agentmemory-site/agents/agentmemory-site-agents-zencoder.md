---
title: "AgentMemory for Zencoder"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/zencoder.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Zencoder."
relates_to:
---

# AgentMemory for Zencoder

> Source: https://www.agent-memory.dev/agents/zencoder.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Zencoder.

In JetBrains, open Settings, then Tools, Zencoder and MCP Servers. Add a local server with the command below.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Zencoder

Use agentmemory as the server name. Keep your existing servers.

```
npx -y @agentmemory/mcp
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory -a zencoder
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-zencoder.md) · [Client documentation](https://docs.zencoder.ai/features/mcp-deep-dive) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
