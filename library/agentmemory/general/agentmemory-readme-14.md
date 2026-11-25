---
title: "agentmemory README: Other agents (cont. 5)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: Other agents (cont. 5)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-13.md
  - by-subject/agentmemory/general/agentmemory-readme-15.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: Other agents (cont. 5).

## Other agents (cont. 5)

| Agent | Config file | Notes |
|---|---|---|
| Antigravity IDE / 2.0 | ~/.gemini/config/mcp_config.json | agentmemory connect antigravity --with-hooks installs MCP and capture hooks in the shared customization directory. See [Antigravity setup and limits](by-subject/agentmemory/docs/agentmemory-docs-plugins-antigravity.md). |
| Antigravity CLI (agy) | ~/.gemini/config/mcp_config.json | agentmemory connect antigravity-cli --with-hooks uses the same MCP and hook configuration as current IDE versions. Existing installations should refresh with --force; see the [upgrade notes](by-subject/agentmemory/docs/agentmemory-docs-plugins-antigravity.md). |
| Kiro | ~/.kiro/settings/mcp.json | agentmemory connect kiro writes the user-level config. Workspace overrides go in .kiro/settings/mcp.json next to your code. |
| Warp | ~/.warp/.mcp.json | agentmemory connect warp writes the standard mcpServers block. Warp also auto-discovers skills from .claude/skills/; once the Claude Code plugin is installed the 9 agentmemory skills (remember, recall, recap, handoff, forget, lesson, commit-context, commit-history, session-history) appear natively in Warp's slash-command palette. |
| Cline (CLI) | ~/.cline/data/settings/cline_mcp_settings.json | agentmemory connect cline writes the standard mcpServers block. Set CLINE_MCP_SETTINGS_PATH to use another settings file. VS Code extension users: paste the same block via Cline Settings → MCP Servers → Edit JSON. |
| Continue.dev | ~/.continue/config.yaml (preferred) or config.json (legacy) | agentmemory connect continue creates config.yaml from scratch when neither exists, or modifies existing config.json. If you already have config.yaml the adapter prints the exact block to paste under mcpServers:; it won't silently rewrite your yaml so your existing comments and anchors are preserved. Continue uses array form (not object) for mcpServers. |
| Zed | ~/.config/zed/settings.json | agentmemory connect zed writes under context_servers (Zed's key, NOT mcpServers). Remote MCP servers can be wired via {"url": "..."} instead. |

## Other agents (cont. 6)

| Agent | Config file | Notes |
|---|---|---|
| Droid (Factory.ai) | ~/.factory/mcp.json | agentmemory connect droid writes the standard mcpServers block. Project-scoped overrides go in <repo>/.factory/mcp.json. Pass --with-hooks for native auto-capture. |
| DeepSeek Harness | $DSH_HOME/cordis.patch.yml | agentmemory connect dsh enables MCP tools. Add --with-hooks to load the native capture plugin bundled with AgentMemory. No separate plugin package is needed. [DSH](by-subject/agentmemory/docs/agentmemory-docs-dsh.md). |
| Goose | Goose MCP settings UI | Same mcpServers block; use goose configure → Add Extension → MCP. Direct YAML edit at ~/.config/goose/config.yaml is supported but the schema uses extensions: + cmd (not mcpServers: + command). |
| Aider | n/a | Use the authenticated REST examples to save and search memory from scripts. |
| Supported agents | Skills only | npx skills add rohitg00/agentmemory; choose the skills and agents to install to. |

Sandboxed MCP clients (Flatpak / Snap / restrictive containers) that can't reach the host's localhost: also set "AGENTMEMORY_FORCE_PROXY": "1" in the env block, and point AGENTMEMORY_URL at a route the sandbox can actually reach (e.g. your LAN IP).

## Programmatic access

Use the REST API from any language or the MCP tools from an agent. REST requests use JSON and bearer authentication; see the save and search example.

For direct runtime integration, see the [Python examples](https://github.com/rohitg00/agentmemory/blob/HEAD/examples/python/).

## From source

```bash
git clone https://github.com/rohitg00/agentmemory.git && cd agentmemory
npm install && npm run build && npm start
```

npm start launches the same local server as the installed CLI. Dependencies for automatic setup are listed under Install; the API and viewer bind to 127.0.0.1.
