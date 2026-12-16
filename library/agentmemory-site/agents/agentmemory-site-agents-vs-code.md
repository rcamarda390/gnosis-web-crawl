---
title: "AgentMemory for VS Code"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/vs-code.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for VS Code."
relates_to:
---

# AgentMemory for VS Code

> Source: https://www.agent-memory.dev/agents/vs-code.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for VS Code.

Merge this entry into .vscode/mcp.json. Start the server in the editor and check the tools in Copilot Chat.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect VS Code

Use agentmemory as the server name. Keep your existing servers.

```
{
  "servers": {
    "agentmemory": {
      "type": "stdio",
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
npx skills add rohitg00/agentmemory -a github-copilot
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-vs-code.md) · [Client documentation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
