---
title: "AgentMemory for Docker Agent"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/docker-agent.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Docker Agent."
relates_to:
---

# AgentMemory for Docker Agent

> Source: https://www.agent-memory.dev/agents/docker-agent.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Docker Agent.

Add this toolset to your agent in the YAML file. Run the agent on the same host as AgentMemory.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Docker Agent

Use agentmemory as the server name. Keep your existing servers.

```
toolsets:
  - type: mcp
    command: npx
    args: ["-y", "@agentmemory/mcp"]
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-docker-agent.md) · [Client documentation](https://docs.docker.com/ai/docker-agent/tools/mcp/) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
