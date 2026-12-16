---
title: "AgentMemory for Kilo Code"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/kilo-code.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Kilo Code."
relates_to:
---

# AgentMemory for Kilo Code

> Source: https://www.agent-memory.dev/agents/kilo-code.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Kilo Code.

Merge this local server into your project’s kilo.json.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Kilo Code

Use agentmemory as the server name. Keep your existing servers.

```
{
  "mcp": {
    "agentmemory": {
      "type": "local",
      "command": [
        "npx",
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
npx skills add rohitg00/agentmemory -a kilo
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-kilo-code.md) · [Client documentation](https://kilo.ai/docs/automate/mcp/using-in-cli) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
