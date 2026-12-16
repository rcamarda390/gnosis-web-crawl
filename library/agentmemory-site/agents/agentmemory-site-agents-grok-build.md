---
title: "AgentMemory for Grok Build"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/grok-build.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Grok Build."
relates_to:
---

# AgentMemory for Grok Build

> Source: https://www.agent-memory.dev/agents/grok-build.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Grok Build.

Grok Build desktop uses the cursor connector for MCP. Add the AgentMemory plugin for automatic capture.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Grok Build

Skip this command if the agent already has an AgentMemory connection.

```
npx -y @agentmemory/agentmemory@latest connect cursor
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory -a cursor
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-grok-build.md) · [Client documentation](https://docs.grok.com/build/agents-window/mcp) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
