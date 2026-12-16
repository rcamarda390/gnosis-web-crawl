---
title: "AgentMemory for OpenCode"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/opencode.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for OpenCode."
relates_to:
---

# AgentMemory for OpenCode

> Source: https://www.agent-memory.dev/agents/opencode.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for OpenCode.

Connect the MCP bridge through opencode.json. Install the OpenCode capture plugin separately for session history.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect OpenCode

Skip this command if the agent already has an AgentMemory connection.

```
npx -y @agentmemory/agentmemory@latest connect opencode
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-opencode.md) · [Client documentation](https://github.com/rohitg00/agentmemory/tree/main/plugin/opencode) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
