---
title: "AgentMemory for Hermes"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/hermes.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Hermes."
relates_to:
---

# AgentMemory for Hermes

> Source: https://www.agent-memory.dev/agents/hermes.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Hermes.

Install the memory provider and skills in the active Hermes profile. Keep credentials in that profile.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Hermes

Skip this command if the agent already has an AgentMemory connection.

```
npx -y @agentmemory/agentmemory@latest connect hermes
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-hermes.md) · [Client documentation](https://github.com/NousResearch) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
