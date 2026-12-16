---
title: "AgentMemory for pi"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/pi.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for pi."
relates_to:
---

# AgentMemory for pi

> Source: https://www.agent-memory.dev/agents/pi.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for pi.

Install the Pi extension and skills, reload Pi and run /agentmemory-status to check capture and recall.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect pi

Skip this command if the agent already has an AgentMemory connection.

```
npx -y @agentmemory/agentmemory@latest connect pi
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-pi.md) · [Client documentation](https://github.com/rohitg00/agentmemory/tree/main/integrations/pi) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
