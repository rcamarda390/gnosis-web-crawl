---
title: "agentmemory README: Codex CLI (Codex plugin platform) (cont. 1)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: Codex CLI (Codex plugin platform) (cont. 1)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-9.md
  - by-subject/agentmemory/general/agentmemory-readme-11.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: Codex CLI (Codex plugin platform) (cont. 1).

## Codex CLI (Codex plugin platform) (cont. 1)

If your host requires global hooks, mirror the commands into ~/.codex/hooks.json. When MCP is already wired, the current connector needs --force to reach hook installation:

```bash
agentmemory connect codex --with-hooks --force
```

This merges global hooks and rewrites the agentmemory MCP entry, preserving unrelated entries. Review any custom agentmemory endpoint settings before using --force. Re-run after upgrading to refresh script paths. Enable either native plugin hooks or global copies to avoid duplicate capture.

## GitHub Copilot CLI

For VS Code agent mode, use the [Copilot MCP and automatic-capture guide](by-subject/agentmemory/docs/agentmemory-docs-plugins-copilot.md). The CLI connector does not configure VS Code.

```bash
# MCP-only wiring
agentmemory connect copilot-cli

# Alternatively, full hooks/skills plugin from the GitHub subdir
copilot plugin install rohitg00/agentmemory:plugin
```

agentmemory connect copilot-cli merges mcpServers.agentmemory into ~/.copilot/mcp-config.json (or $COPILOT_HOME/mcp-config.json when COPILOT_HOME is set) and preserves existing servers. WSL connect is supported only when the target agent is installed in that same WSL environment. Copilot picks up the MCP server on next launch or after /mcp. Install the plugin as well when you want the full hook/skill experience.

## Cursor

```bash
# MCP wiring
agentmemory connect cursor
```

Then add the native hooks: Settings → Plugins → Add marketplace → select an agentmemory checkout (the directory containing .cursor-plugin/plugin.json), enable the agentmemory plugin, and reload the window.

The plugin provides lifecycle capture, workspace-aware project attribution, skills and MCP. Enable either the plugin hooks or manual hooks in ~/.cursor/hooks.json to avoid duplicate capture.

Full guide: [integrations/cursor/](https://github.com/rohitg00/agentmemory/blob/HEAD/integrations/cursor/)

## Pi, Oh My Pi and DeepSeek Harness

```bash
agentmemory connect pi --with-mcp
agentmemory connect omp --with-mcp
agentmemory connect dsh --with-hooks
```

Choose the command for your host. Pi and OMP install native recall/capture, offline replay and 17 skills; --with-mcp adds the full toolset. Run /reload in Pi or restart OMP, then check /agentmemory-status. DSH installs MCP and the bundled capture plugin; restart DSH after connecting.

Pi also supports an installable @agentmemory/pi package. See the [Pi package guide](https://github.com/rohitg00/agentmemory/blob/HEAD/integrations/pi/) for local installation and npm availability. Use one installation method per host.

Guides: [Pi](https://github.com/rohitg00/agentmemory/blob/HEAD/integrations/pi/), [Oh My Pi](https://github.com/rohitg00/agentmemory/blob/HEAD/integrations/omp/), [DSH](by-subject/agentmemory/docs/agentmemory-docs-dsh.md).

## OpenClaw (ClawHub)

agentmemory is listed on ClawHub: [clawhub.ai/plugins/agentmemory](https://clawhub.ai/plugins/agentmemory).

```bash
# 1. start the memory server in a separate terminal
npx -y @agentmemory/agentmemory@latest

# 2. install the plugin from ClawHub
openclaw plugins install clawhub:agentmemory
```

Then select agentmemory as the memory plugin and allow it to read conversations in ~/.openclaw/openclaw.json: set plugins.slots.memory to "agentmemory" and plugins.entries.agentmemory.hooks.allowConversationAccess to true. Without conversation access, capture is blocked. Restart OpenClaw and run openclaw config validate.

agentmemory connect openclaw does the same from an installed package: it installs the plugin and skills, selects the memory slot and grants conversation access. Add --with-mcp for the full MCP tool set. Full guide: [integrations/openclaw/](https://github.com/rohitg00/agentmemory/blob/HEAD/integrations/openclaw/).
