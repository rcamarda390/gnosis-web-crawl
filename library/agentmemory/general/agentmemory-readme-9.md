---
title: "agentmemory README: Claude Code (one block, paste it) (cont. 1)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: Claude Code (one block, paste it) (cont. 1)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-8.md
  - by-subject/agentmemory/general/agentmemory-readme-10.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: Claude Code (one block, paste it) (cont. 1).

## Claude Code (one block, paste it) (cont. 1)

This command configures the MCP server and merges the bundled hooks into Claude Code’s user configuration. When CLAUDE_CONFIG_DIR is unset, empty, or whitespace-only, it uses ~/.claude.json for MCP and ~/.claude/settings.json for hooks. Other directory values are used exactly as provided, including leading and trailing whitespace. For a custom directory, set CLAUDE_CONFIG_DIR to the same non-empty value for this command and Claude Code; the files are then $CLAUDE_CONFIG_DIR/.claude.json and $CLAUDE_CONFIG_DIR/settings.json, respectively. Claude Code must receive this value in its launch environment, even if the connector reads it from AgentMemory’s .env. Create the custom directory before running this command; otherwise, the connector skips Claude Code as not detected. If the shell value is whitespace-only, unset CLAUDE_CONFIG_DIR before launching Claude Code so it also uses the default profile. Use an absolute path. Relative paths are resolved from the working directory, so both commands must run from the same directory.

Hook commands use absolute paths to the installed package’s bundled plugin/ directory. Re-run the command after upgrading agentmemory to refresh those paths. User entries in the configuration files are preserved; only previous agentmemory entries are replaced. Using /plugin install remains the recommended approach.

For a remote server with the plugin, enter its https:// URL and secret in the plugin settings that Claude Code asks for when you enable the plugin. The hooks and the bundled MCP server read both from there. With the URL setting empty, they use AGENTMEMORY_URL from your environment, then http://localhost:3111; with the secret setting empty, they send only the local server's own secret, and only to a loopback address. With agentmemory connect claude-code there are no plugin settings: set AGENTMEMORY_URL and AGENTMEMORY_SECRET in the environment that starts Claude Code.

## Codex CLI (Codex plugin platform)

Agent Memory is listed in the [OpenAI plugin directory](https://chatgpt.com/plugins/plugins_6ac50a1b89948191906ff15c72357972). That listing adds the 17 skills only. Start the memory server and wire its MCP server with agentmemory connect codex so the skills can call the memory tools. For the MCP server, hooks and skills in one plugin, use the repository marketplace below.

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
- 9 invocable skills: /recall, /remember, /session-history, /forget, /recap, /handoff, /lesson, /commit-context, /commit-history, plus 8 reference skills the agent loads on demand (memory discipline, MCP tools, REST API, config, agents, hooks, architecture, and the skill-authoring guide)

Codex's hook engine injects CLAUDE_PLUGIN_ROOT into hook subprocesses (per [codex-rs/hooks/src/engine/discovery.rs](https://github.com/openai/codex/blob/main/codex-rs/hooks/src/engine/discovery.rs)), so the same hook scripts work across both hosts without duplication. Subagent / SessionEnd / Notification / TaskCompleted / PostToolUseFailure events are Claude-Code-only and are not registered for Codex.

#### Codex hook trust and compatibility

Native plugin hook dispatch is verified with Codex CLI 0.150.1. Trust the plugin hooks before expecting capture. Desktop behavior depends on its bundled runtime; check /hooks and confirm a captured event before enabling a workaround.
