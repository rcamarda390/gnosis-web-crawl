---
title: "agentmemory README: Other agents (cont. 1)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: Other agents (cont. 1)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-11.md
  - by-subject/agentmemory/general/agentmemory-readme-13.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: Other agents (cont. 1).

## Other agents (cont. 1)

```json
"agentmemory": {
  "command": "npx",
  "args": ["-y", "@agentmemory/mcp"],
  "env": {
    "AGENTMEMORY_URL": "${AGENTMEMORY_URL}",
    "AGENTMEMORY_SECRET": "${AGENTMEMORY_SECRET}"
  }
}
```

Merge this entry into the existing mcpServers object in the host's config file; don't replace the file. If the file already has other servers, add agentmemory next to them as another key inside mcpServers. If mcpServers is missing entirely, paste the block inside { "mcpServers": { ... } }. The ${VAR} placeholders inherit AGENTMEMORY_URL / AGENTMEMORY_SECRET from the shell at MCP-server launch; unset vars pass empty strings and the shim falls back to http://localhost:3111. One wired entry covers both local and remote (k8s / reverse-proxied) deployments.

## Other agents (cont. 2)

| Agent | Config file | Notes |
|---|---|---|
| Cursor (MCP only) | ~/.cursor/mcp.json | Merge into mcpServers, or agentmemory connect cursor. One-click deeplink also available on the website. |
| Cursor (full plugin) | .cursor-plugin/ | Cursor Marketplace listing or Settings → Plugins → local checkout. Registers lifecycle hooks via a thin adapter that delegates to the canonical plugin/scripts/*.mjs, plus skills and MCP. The adapter resolves the workspace Cursor does not reliably report. See Cursor. Works in the Cursor IDE and cursor-agent CLI. |
| Claude Desktop | claude_desktop_config.json (Application Support) | Merge into mcpServers. Restart Claude Desktop after editing. |
| Cline / Roo Code / Kilo Code | Cline MCP settings (Settings UI → MCP Servers → Edit) | Same mcpServers block. |
| Devin CLI (MCP + hooks) | ~/.config/devin/config.json | agentmemory connect devin merges the MCP entry; --with-hooks adds six native auto-capture hooks (SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, Stop, SessionEnd) with Devin's lowercase tool matchers. Verify with devin mcp list and /hooks inside devin. |
| Devin CLI (full plugin) | plugin/.devin-plugin/ | devin plugins install ./plugin from a checkout registers all 17 skills as /agentmemory:<skill> slash commands plus the MCP server. Devin plugin hooks cannot fire SessionStart/SessionEnd, so pair it with connect devin --with-hooks for full session capture. |
| Devin (cloud) | Settings → Connections → MCP servers | Add a custom MCP (STDIO): command npx, args -y @agentmemory/mcp@latest, env AGENTMEMORY_URL pointing at a network-reachable agentmemory deployment plus AGENTMEMORY_SECRET (cloud sessions cannot reach localhost — see [deploy/](https://github.com/rohitg00/agentmemory/blob/HEAD/deploy/)). Store the secret in Devin Secrets, then use "Test listing tools" to verify all 54 tools appear. |
| Gemini CLI | ~/.gemini/settings.json | gemini mcp add agentmemory npx -y @agentmemory/mcp --scope user (auto-merges). |
