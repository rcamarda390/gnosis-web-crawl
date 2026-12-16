---
title: "AgentMemory for Qwen Code"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/qwen.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Qwen Code."
relates_to:
---

# AgentMemory for Qwen Code

> Source: https://www.agent-memory.dev/agents/qwen.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Qwen Code.

The Qwen extension adds project memory instructions and MCP tools for explicit saves and recall.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Qwen Code

Select agentmemory in the marketplace prompt. Restart Qwen and check for a connected server with qwen mcp list.

```
qwen extensions install https://github.com/rohitg00/agentmemory --ref main
```

### MCP only

Use this instead of the plugin. Skip this command if the agent already has an AgentMemory connection.

```
npx -y @agentmemory/agentmemory@latest connect qwen
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-qwen.md) · [Client documentation](https://github.com/rohitg00/agentmemory/blob/main/docs/plugins/terminal.md#qwen-code) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
