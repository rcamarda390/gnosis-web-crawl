---
title: "AgentMemory for Aider"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/aider.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Aider."
relates_to:
---

# AgentMemory for Aider

> Source: https://www.agent-memory.dev/agents/aider.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Aider.

Run this REST request alongside Aider to retrieve prior decisions. Share only relevant results with your session.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Aider

Replace <secret> locally with your server secret. Keep it out of shared examples.

```
curl http://localhost:3111/agentmemory/smart-search \
  -H "Authorization: Bearer <secret>" \
  -H "Content-Type: application/json" \
  -d '{"query": "auth refresh"}'
```

## Verify

Check for a successful HTTP response. An empty result is valid.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-aider.md) · [Client documentation](https://github.com/Aider-AI/aider) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
