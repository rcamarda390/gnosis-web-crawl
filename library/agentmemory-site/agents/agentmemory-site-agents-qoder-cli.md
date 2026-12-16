---
title: "AgentMemory for Qoder CLI"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/qoder-cli.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Qoder CLI."
relates_to:
---

# AgentMemory for Qoder CLI

> Source: https://www.agent-memory.dev/agents/qoder-cli.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Qoder CLI.

Add the server from your terminal. In Qoder, run /mcp reload.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Qoder CLI

Skip this command if the agent already has an AgentMemory connection.

```
qoder mcp add agentmemory -- npx -y @agentmemory/mcp
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory -a qoder
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-qoder-cli.md) · [Client documentation](https://docs.qoder.com/cli/mcp-servers) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
