---
title: "AgentMemory for Droid"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/droid.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Droid."
relates_to:
---

# AgentMemory for Droid

> Source: https://www.agent-memory.dev/agents/droid.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Droid.

Configure MCP in ~/.factory/mcp.json. Add --with-hooks for capture and check /mcp inside Droid.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Droid

Skip this command if the agent already has an AgentMemory connection.

```
npx -y @agentmemory/agentmemory@latest connect droid
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-droid.md) · [Client documentation](https://docs.factory.ai/cli) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
