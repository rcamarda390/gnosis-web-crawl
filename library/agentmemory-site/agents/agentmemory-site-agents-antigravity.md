---
title: "AgentMemory for Antigravity IDE"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/antigravity.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Antigravity IDE."
relates_to:
---

# AgentMemory for Antigravity IDE

> Source: https://www.agent-memory.dev/agents/antigravity.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Antigravity IDE.

MCP and capture hooks for the editor. Skip this step if you already connected Antigravity CLI.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Antigravity IDE

This command enables capture hooks. Review the changes before you confirm.

```
npx -y @agentmemory/agentmemory@latest connect antigravity --with-hooks
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory -a antigravity
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-antigravity.md) · [Client documentation](https://github.com/rohitg00/agentmemory/blob/main/docs/plugins/antigravity.md) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
