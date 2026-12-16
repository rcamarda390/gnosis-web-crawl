---
title: "AgentMemory for Antigravity CLI"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/antigravity-cli.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Antigravity CLI."
relates_to:
---

# AgentMemory for Antigravity CLI

> Source: https://www.agent-memory.dev/agents/antigravity-cli.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Antigravity CLI.

Use this for agy, the successor to Gemini CLI. The CLI and IDE share MCP and hook settings.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Antigravity CLI

This command enables capture hooks. Review the changes before you confirm.

```
npx -y @agentmemory/agentmemory@latest connect antigravity-cli --with-hooks
```

## Optional memory skills

Skip this if your plugin includes skills.

```
npx skills add rohitg00/agentmemory -a antigravity-cli
```

## Legacy Gemini CLI only

Use this extension only for the older gemini client.

```
gemini extensions install https://github.com/rohitg00/agentmemory --ref main
```

Alternatively, connect through MCP only.

```
npx -y @agentmemory/agentmemory@latest connect gemini-cli
```

## Verify

Check agy mcp list. Save a test command and recall it in a fresh session. Verify the returned memory ID. A headless session can finish even when a tool was denied.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-antigravity-cli.md) · [Client documentation](https://github.com/rohitg00/agentmemory/blob/main/docs/plugins/antigravity.md) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
