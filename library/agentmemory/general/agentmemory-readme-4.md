---
title: "agentmemory README: Docker Sandboxes"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Docker Sandboxes."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-3.md
  - by-subject/agentmemory/general/agentmemory-readme-5.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Docker Sandboxes.

## Docker Sandboxes

If you use [Docker Sandboxes](https://docs.docker.com/ai/sandboxes/), launch Claude Code or Codex from your project directory in a new, named sandbox with the experimental v3 kit [sbx/agentmemory](https://hub.docker.com/r/sbx/agentmemory):

```bash
sbx run claude --name agentmemory-claude --kit docker.io/sbx/agentmemory:latest .
sbx run codex --name agentmemory-codex --kit docker.io/sbx/agentmemory:latest .
```

Use an unused name when adding the kit: [existing sandboxes keep the kits they were created with](https://docs.docker.com/ai/sandboxes/customize/use-kits/#reuse-a-sandbox). To reattach later, run sbx run --name agentmemory-claude or sbx run --name agentmemory-codex without --kit.

The kit registers the agentmemory-sbx MCP server for keyword search and explicit memory storage without a model provider API key. Memory stays inside the sandbox, survives stop/start once written to disk, and is deleted when the sandbox is removed. The REST API and viewer listen only on loopback inside the sandbox; no ports are published.

This kit is not a standalone docker run image. For that, use the [self-hosting image](https://github.com/rohitg00/agentmemory/blob/v0.9.36/deploy/README.md#prebuilt-image).

<h2 id="works-with-every-agent"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-agents.svg"><img src="assets/tags/section-agents.svg" alt="Works with every agent" height="32" /></picture></h2>

Browse [agent and client setup guides](by-subject/agentmemory-site/general/agentmemory-site-agents.md) or use the [JSON catalog](https://www.agent-memory.dev/agents.json) to find the right command and where to run it. The [connector reference](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/agentmemory-agents/REFERENCE.md) lists the names accepted by agentmemory connect. Other clients can use MCP or REST directly.

## Docker Sandboxes (cont. 1)

For a terminal plugin, choose [Grok Build TUI](by-subject/agentmemory/docs/agentmemory-docs-plugins-terminal.md), [Kimi Code CLI](by-subject/agentmemory/docs/agentmemory-docs-plugins-terminal.md), [Qwen Code](by-subject/agentmemory/docs/agentmemory-docs-plugins-terminal.md) or [legacy Gemini CLI](by-subject/agentmemory/docs/agentmemory-docs-plugins-terminal.md). Choose one setup per client to avoid registering the same server twice.

A successful MCP connection lets an agent call tools. Automatic capture needs a native integration or hooks. To verify capture separately, perform a supported action in a new session and look for it in the viewer.
