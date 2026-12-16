---
title: "AgentMemory for Cline"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/cline.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Cline."
relates_to:
---

# AgentMemory for Cline

> Source: https://www.agent-memory.dev/agents/cline.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Cline.

Configure Cline CLI through cline_mcp_settings.json. For the editor extension, use Cline’s MCP Servers settings instead.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Cline

Skip this command if the agent already has an AgentMemory connection.

```
npx -y @agentmemory/agentmemory@latest connect cline
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-cline.md) · [Client documentation](https://github.com/cline/cline) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
