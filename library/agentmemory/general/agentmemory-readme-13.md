---
title: "agentmemory README: Other agents (cont. 3)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: Other agents (cont. 3)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-12.md
  - by-subject/agentmemory/general/agentmemory-readme-14.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: Other agents (cont. 3).

## Other agents (cont. 3)

| Agent | Config file | Notes |
|---|---|---|
| GitHub Copilot CLI (MCP only) | ~/.copilot/mcp-config.json | agentmemory connect copilot-cli merges mcpServers.agentmemory; Copilot picks it up on next launch or /mcp. |
| GitHub Copilot CLI (full plugin) | Copilot plugin install | copilot plugin install rohitg00/agentmemory:plugin for the plugin from the GitHub subdir. |
| OpenClaw | ~/.openclaw/openclaw.json | openclaw plugins install clawhub:agentmemory installs the [ClawHub listing](https://clawhub.ai/plugins/agentmemory); agentmemory connect openclaw installs the same plugin and also selects plugins.slots.memory and grants hooks.allowConversationAccess, without which capture is blocked. Add --with-mcp for the full tool set. See [integrations/openclaw](https://github.com/rohitg00/agentmemory/blob/HEAD/integrations/openclaw/). |
| Codex CLI (MCP only) | .codex/config.toml | TOML shape: codex mcp add agentmemory -- npx -y @agentmemory/mcp, or add [mcp_servers.agentmemory] manually. |
| Codex CLI (skills, official listing) | [OpenAI plugin directory](https://chatgpt.com/plugins/plugins_6ac50a1b89948191906ff15c72357972) | Adds the 17 skills. Pair it with agentmemory connect codex for the MCP server. |
| Codex CLI (full plugin) | Codex plugin marketplace | codex plugin marketplace add rohitg00/agentmemory then codex plugin add agentmemory@agentmemory. Registers MCP + 6 lifecycle hooks + 17 skills. Trust hooks and verify capture in your host; see [Codex setup and validation](by-subject/agentmemory/docs/agentmemory-docs-plugins-codex-local.md). |
| OpenCode (MCP only) | opencode.json | Different shape: top-level mcp key, command as array: {"mcp": {"agentmemory": {"type": "local", "command": ["npx", "-y", "@agentmemory/mcp"], "enabled": true}}}. |

## Other agents (cont. 4)

| Agent | Config file | Notes |
|---|---|---|
| OpenCode (full plugin) | plugin/opencode/ | 22 auto-capture hooks covering session lifecycle, messages, tools, errors. Project attribution is per-session, so one OpenCode process spanning several repositories files each session under its own project. Two slash commands (/recall, /remember). Copy plugin/opencode/ into your OpenCode workspace and add the plugin entry to opencode.json. See [plugin/opencode/README.md](https://github.com/rohitg00/agentmemory/blob/HEAD/plugin/opencode/README.md) for the full hook table + gap analysis. |
| pi | Active Pi agent directory, default ~/.pi/agent | agentmemory connect pi --with-mcp installs native recall/capture, offline replay, 17 skills and the full MCP toolset. Or build integrations/pi and use pi install ./integrations/pi; after npm publication, pi install npm:@agentmemory/pi. Use one method and run /reload. See [setup and migration](https://github.com/rohitg00/agentmemory/blob/HEAD/integrations/pi/). |
| Oh My Pi (OMP) | Active OMP agent directory, default ~/.omp/agent/config.yml | agentmemory connect omp --with-mcp installs native recall/capture, offline replay, 17 skills and the full MCP toolset. Restart OMP and run /agentmemory-status. See [setup, profiles and commands](https://github.com/rohitg00/agentmemory/blob/HEAD/integrations/omp/). |
| Hermes Agent | $HERMES_HOME/config.yaml, default ~/.hermes/config.yaml | hermes plugins install agentmemory installs the [Hermes catalog entry](https://hermes-agent.nousresearch.com/marketplace/agentmemory) at its reviewed commit. agentmemory connect hermes installs the native provider and skills. Configure its scoped credentials with hermes memory setup. Add --with-mcp for the wider tool surface. See [setup and scope](https://github.com/rohitg00/agentmemory/blob/HEAD/integrations/hermes/). |
| Qwen Code | ~/.qwen/settings.json | agentmemory connect qwen writes the standard mcpServers block. Hook payload is field-compatible with Claude Code, so the existing 12-hook scripts work without modification; wire them via the hooks section in the same settings.json. |
