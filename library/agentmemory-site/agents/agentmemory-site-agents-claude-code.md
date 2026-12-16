---
title: "AgentMemory for Claude Code"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/claude-code
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Claude Code."
relates_to:
---

# AgentMemory for Claude Code

> Source: https://www.agent-memory.dev/agents/claude-code · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Claude Code.

Connect MCP tools through ~/.claude.json. Install the Claude Code plugin for automatic capture and memory skills.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Claude Code

Skip this command if the agent already has an AgentMemory connection.

```
npx -y @agentmemory/agentmemory@latest connect claude-code
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-claude-code.md) · [Client documentation](https://github.com/rohitg00/agentmemory#claude-code-one-block-paste-it) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
