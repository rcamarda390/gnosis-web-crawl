---
title: "AgentMemory for Dexto"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/dexto.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Dexto."
relates_to:
---

# AgentMemory for Dexto

> Source: https://www.agent-memory.dev/agents/dexto.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Dexto.

Add this server under mcpServers in your agent’s YAML configuration.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Dexto

Use agentmemory as the server name. Keep your existing servers.

```
mcpServers:
  agentmemory:
    type: stdio
    command: npx
    args: ["-y", "@agentmemory/mcp"]
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory -a dexto
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-dexto.md) · [Client documentation](https://cli.dexto.ai/docs/guides/configuring-dexto/mcpConfiguration) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
