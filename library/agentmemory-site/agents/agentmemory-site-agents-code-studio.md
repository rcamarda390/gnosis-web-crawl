---
title: "AgentMemory for Code Studio"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/code-studio.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Code Studio."
relates_to:
---

# AgentMemory for Code Studio

> Source: https://www.agent-memory.dev/agents/code-studio.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Code Studio.

In Settings, open MCP Servers and choose Custom Server. Add a server with Command (stdio).

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Code Studio

Use agentmemory as the server name. Keep your existing servers.

```
npx -y @agentmemory/mcp
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory -a codestudio
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-code-studio.md) · [Client documentation](https://help.syncfusion.com/code-studio/customization/mcp/customservers) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
