---
title: "Connectors: Available adapters (cont. 1)"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/connectors.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Connectors: Available adapters (cont. 1)."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors-2.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors-4.md
---

# Connectors

> Source: https://www.agent-memory.dev/docs/connectors.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Connectors: Available adapters (cont. 1).

## Available adapters (cont. 1)

| Agent | Integration | What connect writes |
| - | - | - |
| [Claude Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-claude-code.md) | MCP + hooks | mcpServers.agentmemory in ~/.claude.json; --with-hooks merges the bundled hook manifest into ~/.claude/settings.json |
| [GitHub Copilot CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-copilot-cli.md) | MCP | ~/.copilot/mcp-config.json; install the plugin for full hooks and skills coverage |
| [Codex CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-codex.md) | MCP + hooks | ~/.codex/config.toml; --with-hooks writes the global ~/.codex/hooks.json fallback |
| [Cursor](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-cursor.md) | Plugin (10 hooks + 18 skills + MCP) or MCP only | .cursor-plugin/ / ~/.cursor/mcp.json |
| [Devin](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-devin.md) | MCP + 6 hooks, or plugin (18 skills) | ~/.config/devin/config.json / plugin/.devin-plugin/ |
| [Gemini CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-gemini-cli.md) | MCP | ~/.gemini/settings.json |
| [Qwen Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-qwen.md) | MCP | ~/.qwen/settings.json |
| [Antigravity](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-antigravity.md) | MCP | mcp_config.json in the Antigravity user config dir |
| [Antigravity CLI (agy)](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-antigravity.md) | MCP + hooks | ~/.gemini/config/mcp_config.json; --with-hooks merges ~/.gemini/config/hooks.json |
| [Kiro](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-kiro.md) | MCP | ~/.kiro/settings/mcp.json |
| [Warp](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-warp.md) | MCP | ~/.warp/.mcp.json |
| [Cline](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-cline.md) | MCP | ~/.cline/mcp.json (CLI); VS Code users paste the same block via Cline settings |
| [Continue](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-continue.md) | MCP | ~/.continue/config.yaml (prints a merge snippet) or legacy config.json when no yaml exists |

## Available adapters (cont. 2)

| Agent | Integration | What connect writes |
| - | - | - |
| [Zed](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-zed.md) | MCP | Zed settings.json under context_servers |
| [Droid (Factory.ai)](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-droid.md) | MCP + hooks | ~/.factory/mcp.json; --with-hooks merges ~/.factory/hooks.json |
| [DeepSeek Harness](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-other-mcp-clients.md) | MCP + hooks | Updates $DSH_HOME/cordis.patch.yml with MCP; --with-hooks adds the bundled native dist/integrations/dsh.mjs plugin |
| [OpenCode](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-opencode.md) | MCP + plugin | Top-level mcp key in ~/.config/opencode/opencode.json; the bundled capture plugin in plugin/opencode/ adds auto-capture |
| [OpenClaw](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-openclaw.md) | Native plugin + skills; optional MCP | Installs in the active state directory and selects the memory slot in openclaw.json; --with-mcp adds mcp.servers.agentmemory. Also on [ClawHub](https://clawhub.ai/plugins/agentmemory): openclaw plugins install clawhub:agentmemory |
| [Hermes Agent](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-hermes.md) | Native provider + skills; optional MCP | Installs in $HERMES_HOME/plugins/agentmemory and enables it in config.yaml; configure credentials with hermes memory setup. Also in the [Hermes plugin catalog](https://hermes-agent.nousresearch.com/marketplace/agentmemory): hermes plugins install agentmemory |
| [Pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-pi.md) | Native extension + skills; optional MCP | Installs in ~/.pi/agent/agentmemory and registers settings.json.packages; --with-mcp adds tools in mcp.json |
| [Oh My Pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-omp.md) | Native extension + skills; optional MCP | Installs in ~/.omp/agent/agentmemory and registers extensions in config.yml or config.yaml |
