---
title: "AgentMemory for Kimi Code CLI"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/kimi-code-cli.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Kimi Code CLI."
relates_to:
---

# AgentMemory for Kimi Code CLI

> Source: https://www.agent-memory.dev/agents/kimi-code-cli.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Kimi Code CLI.

Kimi’s plugin includes the memory skills and a local MCP bridge. Save and recall decisions on request.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Kimi Code CLI

Run this inside Kimi Code CLI. Run /reload, then /plugins info agentmemory. Check that the MCP server is enabled.

```
/plugins install https://github.com/rohitg00/agentmemory/tree/main
```

### MCP only

Use this instead of the plugin. Merge the agentmemory entry into ~/.kimi-code/mcp.json, then start a new session.

```
{
  "mcpServers": {
    "agentmemory": {
      "command": "npx",
      "args": ["-y", "@agentmemory/mcp"]
    }
  }
}
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-kimi-code-cli.md) · [Client documentation](https://github.com/rohitg00/agentmemory/blob/main/docs/plugins/terminal.md#kimi-code-cli) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
