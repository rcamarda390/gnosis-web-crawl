---
title: "AgentMemory for Devin CLI"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/devin.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Devin CLI."
relates_to:
---

# AgentMemory for Devin CLI

> Source: https://www.agent-memory.dev/agents/devin.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Devin CLI.

Configure MCP in Devin’s user settings. Add --with-hooks to capture activity and verify with /hooks in Devin.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Devin CLI

Skip this command if the agent already has an AgentMemory connection.

```
npx -y @agentmemory/agentmemory@latest connect devin
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-devin.md) · [Client documentation](https://devin.ai) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
