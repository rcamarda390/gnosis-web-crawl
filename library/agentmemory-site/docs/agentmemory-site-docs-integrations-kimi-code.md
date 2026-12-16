---
title: "Kimi Code CLI"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/kimi-code.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Kimi Code CLI."
relates_to:
---

# Kimi Code CLI

> Source: https://www.agent-memory.dev/docs/integrations/kimi-code.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Kimi Code CLI.

> Load the AgentMemory skills and MCP bridge in Kimi Code CLI and check a saved decision in a fresh session.
Start npx -y @agentmemory/agentmemory@latest in a separate terminal with Node.js 20 or newer. Keep it running. Use a single AgentMemory connection in Kimi. Skip the plugin if you want to keep a manual MCP entry.

## Setup

Review the [plugin manifest](https://github.com/rohitg00/agentmemory/blob/main/.kimi-plugin/plugin.json) and its bundled bridge. Run these commands \*\*inside Kimi\*\*.
```text theme={"dark"}
/plugins install https://github.com/rohitg00/agentmemory/tree/main
/reload
/plugins info agentmemory
```
To install a reviewed revision, open Kimi at the root of a clean checkout and use /plugins install . for the first command. Keep credentials, local data and dependencies outside the checkout because the installer can copy the directory.

## Verify the connection

Confirm that Kimi lists the [shared skills](by-subject/agentmemory-site/docs/agentmemory-site-docs-skills.md) and enables the AgentMemory MCP server. The plugin exposes memory tools without automatic session capture. [Verify a handoff](by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md) to check that the tools can reach your server.
For MCP alone, merge the [standard MCP entry](https://github.com/rohitg00/agentmemory#standard-mcp-block) into ~/.kimi-code/mcp.json instead of installing the plugin.
