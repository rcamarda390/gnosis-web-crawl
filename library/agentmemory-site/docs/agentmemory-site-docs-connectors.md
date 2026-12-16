---
title: "Connectors"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/connectors.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Connectors."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors-2.md
---

# Connectors

> Source: https://www.agent-memory.dev/docs/connectors.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Connectors.

> Connect native plugins, skills, hooks, and MCP clients

```bash theme={"dark"}
npx @agentmemory/agentmemory connect
```

No argument opens an interactive picker over detected agents; connect <agent> wires one. Adapters preserve unrelated configuration and back up files they replace. Native integrations also check managed files before updating them; customized files require --force.

## Choose your agent

Choose one connection per client. Find more clients in the [agent directory](by-subject/agentmemory-site/general/agentmemory-site-agents.md).

## Native plugin or extension

These clients support native integrations. Check the guide for your install method to see which hooks run and whether you need to enable capture.

> [card] [Claude Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-claude-code.md)
>
> Plugin: hooks, skills, MCP

> [card] [Codex](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-codex.md)
>
> Plugin: hooks, skills, MCP

> [card] [Cursor](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-cursor.md)
>
> Plugin: hooks, skills, MCP

> [card] [GitHub Copilot](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-copilot-cli.md)
>
> CLI plugin and MCP

> [card] [Hermes Agent](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-hermes.md)
>
> Native memory provider

> [card] [Oh My Pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-omp.md)
>
> Native extension and skills

> [card] [OpenClaw](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-openclaw.md)
>
> Native memory plugin

> [card] [OpenCode](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-opencode.md)
>
> Capture plugin and MCP

> [card] [Pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-pi.md)
>
> Native extension and skills

## Terminal plugins and extensions

These plugins let your agent save and recall decisions through MCP. They leave background capture off. If your client already has an AgentMemory MCP entry, keep that setup or remove the entry before installing a plugin.

> [card] [Grok Build TUI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-grok-build.md)
>
> Install the terminal plugin and check its MCP handshake.

> [card] [Kimi Code CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-kimi-code.md)
>
> Install the plugin and reload it from inside Kimi.

> [card] [Qwen Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-qwen.md)
>
> Choose the extension or MCP setup. Add hooks manually if needed.

> [card] [Gemini CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-gemini-cli.md)
>
> Use the legacy extension for the gemini command.

## Hooks and MCP

Lifecycle hooks capture sessions automatically. The MCP server gives the agent the memory tools.

> [card] [Antigravity](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-antigravity.md)
>
> Shared hooks and MCP

> [card] [DeepSeek Harness](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-other-mcp-clients.md)
>
> MCP and native capture

> [card] [Devin](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-devin.md)
>
> CLI hooks and MCP

> [card] [Droid](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-droid.md)
>
> Capture hooks and MCP

## MCP only

No hooks fire, so the agent calls the memory tools itself. connect writes a memory-usage guideline into the agent's rules file to tell it when. See [MCP only or hooks](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-capture-modes.md).

> [card] [Cline](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-cline.md)
>
> CLI and VS Code

> [card] [Continue](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-continue.md)
>
> MCP and project rules

> [card] [Kiro](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-kiro.md)
>
> MCP and steering rules

> [card] [Warp](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-warp.md)
>
> MCP and skills

> [card] [Zed](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-zed.md)
>
> MCP context server

> [card] [Other clients](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-other-mcp-clients.md)
>
> Any MCP client
