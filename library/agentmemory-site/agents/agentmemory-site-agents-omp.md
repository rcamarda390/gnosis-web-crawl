---
title: "AgentMemory for Oh My Pi"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/omp.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Oh My Pi."
relates_to:
---

# AgentMemory for Oh My Pi

> Source: https://www.agent-memory.dev/agents/omp.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Oh My Pi.

Install the native extension and skills. Restart Oh My Pi and check capture and recall with /agentmemory-status.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Oh My Pi

Skip this command if the agent already has an AgentMemory connection.

```
npx -y @agentmemory/agentmemory@latest connect omp
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-omp.md) · [Client documentation](https://github.com/rohitg00/agentmemory/tree/main/integrations/omp) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
