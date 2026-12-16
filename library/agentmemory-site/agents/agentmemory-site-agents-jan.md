---
title: "AgentMemory for Jan"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/jan.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Jan."
relates_to:
---

# AgentMemory for Jan

> Source: https://www.agent-memory.dev/agents/jan.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Jan.

In Settings, add an MCP server with STDIO transport. Enter npx as the command and -y and @agentmemory/mcp as separate arguments.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Jan

Use agentmemory as the server name. Keep your existing servers.

```
npx -y @agentmemory/mcp
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-jan.md) · [Client documentation](https://docs.jan.ai/desktop/integrations/mcp-servers) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
