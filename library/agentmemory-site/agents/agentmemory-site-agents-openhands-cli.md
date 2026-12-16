---
title: "AgentMemory for OpenHands CLI"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/openhands-cli.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for OpenHands CLI."
relates_to:
---

# AgentMemory for OpenHands CLI

> Source: https://www.agent-memory.dev/agents/openhands-cli.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for OpenHands CLI.

Use a local OpenHands session that can reach your memory server.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect OpenHands CLI

Skip this command if the agent already has an AgentMemory connection.

```
openhands mcp add agentmemory --transport stdio npx -- -y @agentmemory/mcp
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory -a openhands
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-openhands-cli.md) · [Client documentation](https://github.com/OpenHands/docs/blob/main/openhands/usage/cli/command-reference.mdx) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
