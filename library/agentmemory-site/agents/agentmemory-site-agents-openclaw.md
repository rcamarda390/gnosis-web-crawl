---
title: "AgentMemory for OpenClaw"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/openclaw.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for OpenClaw."
relates_to:
---

# AgentMemory for OpenClaw

> Source: https://www.agent-memory.dev/agents/openclaw.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for OpenClaw.

Install native recall, capture and skills in the active OpenClaw profile. Review conversation access before enabling capture.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect OpenClaw

Skip this command if the agent already has an AgentMemory connection.

```
npx -y @agentmemory/agentmemory@latest connect openclaw
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-openclaw.md) · [Client documentation](https://github.com/openclaw/openclaw) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
