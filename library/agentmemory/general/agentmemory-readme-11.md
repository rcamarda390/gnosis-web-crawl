---
title: "agentmemory README: Codex CLI (Codex plugin platform)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Codex CLI (Codex plugin platform)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-10.md
  - by-subject/agentmemory/general/agentmemory-readme-12.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Codex CLI (Codex plugin platform).

## Codex CLI (Codex plugin platform)

Agent Memory is listed in the [OpenAI plugin directory](https://chatgpt.com/plugins/plugins_6ac50a1b89948191906ff15c72357972). That listing installs skills only and may trail the repository. Start the memory server and wire its MCP server with agentmemory connect codex so the skills can call the memory tools. For the MCP server, hooks and skills in one plugin, use the repository marketplace below.

```bash
# 1. start the memory server in a separate terminal
npx -y @agentmemory/agentmemory@latest

# 2. register the agentmemory marketplace and install the plugin
codex plugin marketplace add rohitg00/agentmemory
codex plugin add agentmemory@agentmemory
```

The Codex plugin ships from the same plugin/ directory as the Claude Code plugin. It registers:

- A bundled stdio MCP bridge to the running daemon, with no npm download or fallback store. See the [local Codex guide](by-subject/agentmemory/docs/agentmemory-docs-plugins-codex-local.md) to test an unreleased build.
- 6 lifecycle hooks: SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, PreCompact, Stop
- Action and reference skills, including saved-memory recall and workspace guidance.

Codex's hook engine injects CLAUDE_PLUGIN_ROOT into hook subprocesses (per [codex-rs/hooks/src/engine/discovery.rs](https://github.com/openai/codex/blob/main/codex-rs/hooks/src/engine/discovery.rs)), so the same hook scripts work across both hosts without duplication. Subagent / SessionEnd / Notification / TaskCompleted / PostToolUseFailure events are Claude-Code-only and are not registered for Codex.

#### Codex hook trust and compatibility

Native plugin hook dispatch is verified with Codex CLI 0.150.1. Trust the plugin hooks before expecting capture. Desktop behavior depends on its bundled runtime; check /hooks and confirm a captured event before enabling a workaround.

If your host requires global hooks, preview the change, then install them in ~/.codex/hooks.json.

## Codex CLI (Codex plugin platform) (cont. 1)

```bash
agentmemory connect codex --with-hooks --dry-run
agentmemory connect codex --with-hooks
```

The connector can refresh hooks even when MCP is already configured. Re-run it after upgrading to refresh script paths. Reserve --force for replacing the agentmemory MCP entry after reviewing any custom settings. Enable either native plugin hooks or global copies to avoid duplicate capture.

## GitHub Copilot CLI

For VS Code agent mode, use the [Copilot MCP and automatic-capture guide](by-subject/agentmemory/docs/agentmemory-docs-plugins-copilot.md). The CLI connector does not configure VS Code.

```bash
# MCP-only wiring
agentmemory connect copilot-cli

# Alternatively, full hooks/skills plugin from the GitHub subdir
copilot plugin install rohitg00/agentmemory:plugin
```

agentmemory connect copilot-cli merges mcpServers.agentmemory into ~/.copilot/mcp-config.json (or $COPILOT_HOME/mcp-config.json when COPILOT_HOME is set) and preserves existing servers. WSL connect is supported only when the target agent is installed in that same WSL environment. Copilot picks up the MCP server on next launch or after /mcp. Choose the plugin for hooks and skills, and avoid enabling a duplicate MCP connection.

<a id="cursor"></a>

## Grok Build desktop (Cursor)

The desktop integration keeps the cursor connector name and config path. For the terminal app, use the [Grok Build TUI plugin](by-subject/agentmemory/docs/agentmemory-docs-plugins-terminal.md) or its own ~/.grok/config.toml.

```bash
# Desktop MCP wiring
agentmemory connect cursor
```

Then add the native hooks: Settings → Plugins → Add marketplace → select an agentmemory checkout (the directory containing .cursor-plugin/plugin.json), enable the agentmemory plugin, and reload the window.

The plugin provides lifecycle capture, workspace-aware project attribution, skills and MCP. Enable either the plugin hooks or manual hooks in ~/.cursor/hooks.json to avoid duplicate capture.

Full guide: [integrations/cursor/](https://github.com/rohitg00/agentmemory/blob/v0.9.36/integrations/cursor/)
