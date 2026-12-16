---
title: "AgentMemory for Amazon Q Developer"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/amazon-q-developer.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Amazon Q Developer."
relates_to:
---

# AgentMemory for Amazon Q Developer

> Source: https://www.agent-memory.dev/agents/amazon-q-developer.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Amazon Q Developer.

In the IDE chat, open Tools and add a stdio server. Enter npx as the command, then add -y and @agentmemory/mcp as separate arguments.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Amazon Q Developer

Use agentmemory as the server name. Keep your existing servers.

```
npx -y @agentmemory/mcp
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-amazon-q-developer.md) · [Client documentation](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/mcp-ide.html) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
