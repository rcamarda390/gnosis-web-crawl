---
title: "Grok Build TUI"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/grok-build.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Grok Build TUI."
relates_to:
---

# Grok Build TUI

> Source: https://www.agent-memory.dev/docs/integrations/grok-build.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Grok Build TUI.

> Install the Grok Build terminal plugin and verify its connection to your personal memory server.

This guide covers the grok terminal client. The [desktop plugin](https://github.com/rohitg00/agentmemory/tree/main/integrations/cursor) has a different installer. These steps do not configure Grok Bot.

## Setup

Start npx -y @agentmemory/agentmemory@latest in a separate terminal with Node.js 20 or newer. Keep it running. If you already have an AgentMemory MCP connection, use it or remove it before installing the plugin.

Review the [plugin files](https://github.com/rohitg00/agentmemory/tree/main/integrations/grok) before granting trust. Run these commands in your shell.

```bash theme={"dark"}
grok plugin install rohitg00/agentmemory#integrations/grok --trust
grok plugin details agentmemory
grok mcp doctor --json
```

To use a reviewed local checkout instead, run grok plugin validate ./integrations/grok followed by grok plugin install ./integrations/grok --trust from the repository root.

## Verify the connection

Check the handshake in the doctor output. A connected plugin server can be absent from grok mcp list. Start a new session and [verify a handoff](by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md).

The plugin adds a project memory skill and starts @agentmemory/mcp through npx. It requires the running server. It does not capture sessions automatically or switch to a fallback store.
