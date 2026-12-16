---
title: "AgentMemory for DeepSeek Harness"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/dsh.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for DeepSeek Harness."
relates_to:
---

# AgentMemory for DeepSeek Harness

> Source: https://www.agent-memory.dev/agents/dsh.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for DeepSeek Harness.

Connect MCP and capture hooks through the home profile patch. Check for the agentmemory tools in a new session.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect DeepSeek Harness

This command enables capture hooks. Review the changes before you confirm.

```
npx -y @agentmemory/agentmemory@latest connect dsh --with-hooks
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-dsh.md) · [Client documentation](https://github.com/deepseek-ai/deepseek-harness) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
