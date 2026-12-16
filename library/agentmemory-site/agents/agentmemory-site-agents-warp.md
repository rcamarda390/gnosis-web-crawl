---
title: "AgentMemory for Warp"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/warp.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Warp."
relates_to:
---

# AgentMemory for Warp

> Source: https://www.agent-memory.dev/agents/warp.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Warp.

Register the MCP server in ~/.warp/.mcp.json. Open a new Warp agent session to use the tools.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Warp

Skip this command if the agent already has an AgentMemory connection.

```
npx -y @agentmemory/agentmemory@latest connect warp
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-warp.md) · [Client documentation](https://www.warp.dev) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
