---
title: "AgentMemory for Copilot CLI"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/copilot-cli.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Copilot CLI."
relates_to:
---

# AgentMemory for Copilot CLI

> Source: https://www.agent-memory.dev/agents/copilot-cli.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Copilot CLI.

Connect MCP tools for GitHub Copilot CLI. Use the Copilot plugin for skills and automatic capture.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Copilot CLI

Skip this command if the agent already has an AgentMemory connection.

```
npx -y @agentmemory/agentmemory@latest connect copilot-cli
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-copilot-cli.md) · [Client documentation](https://github.com/rohitg00/agentmemory#github-copilot-cli) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
