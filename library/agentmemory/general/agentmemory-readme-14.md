---
title: "agentmemory README: Other agents (cont. 2)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Other agents (cont. 2)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-13.md
  - by-subject/agentmemory/general/agentmemory-readme-15.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Other agents (cont. 2).

## Other agents (cont. 2)

| Agent | Config file | Notes |
|---|---|---|
| Grok Build desktop / Cursor (MCP only) | ~/.cursor/mcp.json | Merge into mcpServers, or agentmemory connect cursor. One-click deeplink also available on the website. |
| Grok Build desktop / Cursor (full plugin) | .cursor-plugin/ | Cursor Marketplace listing or Settings → Plugins → local checkout. Registers lifecycle hooks via a thin adapter that delegates to the canonical plugin/scripts/*.mjs, plus skills and MCP. The adapter resolves the workspace Cursor does not reliably report. See Cursor. Works in the Cursor IDE and cursor-agent CLI. |
| Claude Desktop | claude_desktop_config.json (Application Support) | Merge into mcpServers. Restart Claude Desktop after editing. |
| Cline / Roo Code | MCP settings | Merge the agentmemory server entry. |
| Kilo Code | kilo.json | Add "agentmemory": {"type":"local","command":["npx","-y","@agentmemory/mcp"]} under mcp. |
| Devin CLI (MCP + hooks) | ~/.config/devin/config.json | agentmemory connect devin merges the MCP entry; --with-hooks adds six native auto-capture hooks (SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, Stop, SessionEnd) with Devin's lowercase tool matchers. Verify with devin mcp list and /hooks inside devin. |
| Devin CLI (full plugin) | plugin/.devin-plugin/ | devin plugins install ./plugin from a checkout registers the bundled skills and the MCP server. Devin plugin hooks cannot fire SessionStart/SessionEnd, so pair it with connect devin --with-hooks for full session capture. |
| Devin (cloud) | Settings → Connections → MCP servers | Run npx -y @agentmemory/mcp@latest with AGENTMEMORY_URL pointing at a reachable HTTPS [deployment](https://github.com/rohitg00/agentmemory/blob/v0.9.36/deploy/). For scoped access set AGENTMEMORY_WORKSPACE_TOKEN via Devin Secrets and verify workspace_search. A trusted client with full personal access can instead use AGENTMEMORY_SECRET and AGENTMEMORY_FORCE_PROXY=1 to require a live daemon. |

## Other agents (cont. 3)

| Agent | Config file | Notes |
|---|---|---|
| Grok Build TUI | [Terminal plugin](by-subject/agentmemory/docs/agentmemory-docs-plugins-terminal.md) | Review the plugin before running grok plugin install rohitg00/agentmemory#integrations/grok --trust. For MCP alone, use grok mcp add agentmemory -- npx -y @agentmemory/mcp. |
| Kimi Code CLI | [Kimi plugin](by-subject/agentmemory/docs/agentmemory-docs-plugins-terminal.md) | Run /plugins install https://github.com/rohitg00/agentmemory/tree/main inside Kimi, then /reload. |
| Gemini CLI (legacy) | ~/.gemini/settings.json | agentmemory connect gemini-cli. For agy use antigravity-cli. |
| GitHub Copilot CLI (MCP only) | ~/.copilot/mcp-config.json | agentmemory connect copilot-cli merges mcpServers.agentmemory; Copilot picks it up on next launch or /mcp. |
| GitHub Copilot CLI (full plugin) | Copilot plugin install | copilot plugin install rohitg00/agentmemory:plugin for the plugin from the GitHub subdir. |
| OpenClaw | ~/.openclaw/openclaw.json | openclaw plugins install clawhub:agentmemory installs the [ClawHub listing](https://clawhub.ai/rohitg00/plugins/agentmemory). Alternatively, agentmemory connect openclaw installs the bundled native plugin and skills, selects plugins.slots.memory and grants hooks.allowConversationAccess, without which capture is blocked. Add --with-mcp to the connector for the MCP tool set. See [integrations/openclaw](https://github.com/rohitg00/agentmemory/blob/v0.9.36/integrations/openclaw/). |
| Codex CLI (MCP only) | ~/.codex/config.toml | TOML shape: codex mcp add agentmemory -- npx -y @agentmemory/mcp, or add [mcp_servers.agentmemory] manually. |
| Codex CLI (skills, official listing) | [OpenAI plugin directory](https://chatgpt.com/plugins/plugins_6ac50a1b89948191906ff15c72357972) | Skills only. Pair it with agentmemory connect codex for the MCP server. |
