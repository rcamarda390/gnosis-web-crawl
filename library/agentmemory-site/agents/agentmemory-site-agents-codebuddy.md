---
title: "AgentMemory for CodeBuddy"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/codebuddy.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for CodeBuddy."
relates_to:
---

# AgentMemory for CodeBuddy

> Source: https://www.agent-memory.dev/agents/codebuddy.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for CodeBuddy.

Add a user-level MCP server with the CodeBuddy CLI.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect CodeBuddy

Skip this command if the agent already has an AgentMemory connection.

```
codebuddy mcp add --scope user agentmemory -- npx -y @agentmemory/mcp
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory -a codebuddy
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-codebuddy.md) · [Client documentation](https://www.codebuddy.ai/docs/cli/mcp) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
