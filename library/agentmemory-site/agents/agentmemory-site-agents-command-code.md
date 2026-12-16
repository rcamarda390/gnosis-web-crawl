---
title: "AgentMemory for Command Code"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/command-code.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Command Code."
relates_to:
---

# AgentMemory for Command Code

> Source: https://www.agent-memory.dev/agents/command-code.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Command Code.

Register the server from your terminal using the Command Code CLI.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Command Code

Skip this command if the agent already has an AgentMemory connection.

```
cmd mcp add agentmemory -- npx -y @agentmemory/mcp
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory -a command-code
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-command-code.md) · [Client documentation](https://commandcode.ai/docs/mcp) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
