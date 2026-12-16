---
title: "AgentMemory for Grok Build TUI"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/grok-build-tui.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Grok Build TUI."
relates_to:
---

# AgentMemory for Grok Build TUI

> Source: https://www.agent-memory.dev/agents/grok-build-tui.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Grok Build TUI.

Grok’s terminal plugin adds the project-memory skill and MCP tools. It saves decisions on request. The desktop app uses a separate plugin.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Grok Build TUI

Review integrations/grok before granting trust. Run grok mcp doctor --json and check the agentmemory handshake.

```
grok plugin install rohitg00/agentmemory#integrations/grok --trust
```

### MCP only

Use this instead of the plugin. Skip this command if the agent already has an AgentMemory connection.

```
grok mcp add agentmemory -- npx -y @agentmemory/mcp
```

## Verify

Ask your agent to save this project’s test command. Start a new session in the same project and ask which command to run.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-grok-build-tui.md) · [Client documentation](https://github.com/rohitg00/agentmemory/blob/main/docs/plugins/terminal.md#grok-build-tui) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
