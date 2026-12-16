---
title: "AgentMemory for Tabnine CLI"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/tabnine-cli.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Tabnine CLI."
relates_to:
---

# AgentMemory for Tabnine CLI

> Source: https://www.agent-memory.dev/agents/tabnine-cli.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Tabnine CLI.

Merge this entry into ~/.tabnine/agent/settings.json.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Tabnine CLI

Use agentmemory as the server name. Keep your existing servers.

```
{
  "mcpServers": {
    "agentmemory": {
      "command": "npx",
      "args": [
        "-y",
        "@agentmemory/mcp"
      ]
    }
  }
}
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory -a tabnine-cli
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-tabnine-cli.md) · [Client documentation](https://docs.tabnine.com/main/getting-started/tabnine-agent/mcp-intro-and-setup/mcp-server-config) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
