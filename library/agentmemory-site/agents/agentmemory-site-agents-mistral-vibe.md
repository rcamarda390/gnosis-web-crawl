---
title: "AgentMemory for Mistral Vibe"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/mistral-vibe.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Mistral Vibe."
relates_to:
---

# AgentMemory for Mistral Vibe

> Source: https://www.agent-memory.dev/agents/mistral-vibe.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Mistral Vibe.

Append this server to ~/.vibe/config.toml for Vibe Code CLI.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Mistral Vibe

Use agentmemory as the server name. Keep your existing servers.

```
[[mcp_servers]]
name = "agentmemory"
transport = "stdio"
command = "npx"
args = ["-y", "@agentmemory/mcp"]
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory -a mistral-vibe
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-mistral-vibe.md) · [Client documentation](https://docs.mistral.ai/vibe/code/cli/mcp-servers) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
