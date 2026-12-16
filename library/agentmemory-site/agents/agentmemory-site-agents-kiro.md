---
title: "AgentMemory for Kiro"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/kiro.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Kiro."
relates_to:
---

# AgentMemory for Kiro

> Source: https://www.agent-memory.dev/agents/kiro.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Kiro.

Configure the user MCP server in ~/.kiro/settings/mcp.json. Check workspace overrides if the tools are missing.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Kiro

Skip this command if the agent already has an AgentMemory connection.

```
npx -y @agentmemory/agentmemory@latest connect kiro
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-kiro.md) · [Client documentation](https://kiro.dev) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
