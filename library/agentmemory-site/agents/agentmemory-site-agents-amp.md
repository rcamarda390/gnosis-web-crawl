---
title: "AgentMemory for Amp"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/amp.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Amp."
relates_to:
---

# AgentMemory for Amp

> Source: https://www.agent-memory.dev/agents/amp.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Amp.

Use the Amp CLI to register a local MCP server in your user settings.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Amp

Skip this command if the agent already has an AgentMemory connection.

```
amp mcp add agentmemory -- npx -y @agentmemory/mcp
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory -a amp
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-amp.md) · [Client documentation](https://ampcode.com/docs/customize/mcp) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
