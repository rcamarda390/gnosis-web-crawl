---
title: "agentmemory README: Other agents (cont. 6)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Other agents (cont. 6)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-15.md
  - by-subject/agentmemory/general/agentmemory-readme-17.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Other agents (cont. 6).

## Other agents (cont. 6)

| Agent | Config file | Notes |
|---|---|---|
| Continue.dev | ~/.continue/config.yaml (preferred) or config.json (legacy) | agentmemory connect continue creates config.yaml from scratch when neither exists, or modifies existing config.json. If you already have config.yaml the adapter prints the exact block to paste under mcpServers:; it won't silently rewrite your yaml so your existing comments and anchors are preserved. Continue uses array form (not object) for mcpServers. |
| Zed | ~/.config/zed/settings.json | agentmemory connect zed writes under context_servers (Zed's key, NOT mcpServers). Remote MCP servers can be wired via {"url": "..."} instead. |
| Droid (Factory.ai) | ~/.factory/mcp.json | agentmemory connect droid writes the standard mcpServers block. Project-scoped overrides go in <repo>/.factory/mcp.json. Pass --with-hooks for native auto-capture. |
| DeepSeek Harness | $DSH_HOME/cordis.patch.yml | agentmemory connect dsh enables MCP tools. Add --with-hooks to load the native capture plugin bundled with AgentMemory. No separate plugin package is needed. [DSH](https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/dsh.md). |
| Goose | Settings → Extensions | Add a custom stdio extension that runs npx -y @agentmemory/mcp. |
| OpenHuman | Manual REST integration | connect openhuman prints guidance. A host-side Memory implementation is required. |
| Aider | n/a | Use the authenticated REST examples to save and search memory from scripts. |
| Supported agents | Skills only | npx skills add rohitg00/agentmemory; choose the skills and agents to install to. |

## Other agents (cont. 7)

Sandboxed MCP clients (Flatpak / Snap / restrictive containers) that can't reach the host's localhost: also set "AGENTMEMORY_FORCE_PROXY": "1" in the env block, and point AGENTMEMORY_URL at a route the sandbox can actually reach (e.g. your LAN IP). All bundled clients require HTTPS for remote memory servers, even without a token. To reach a server that only supports HTTP, use an SSH tunnel to a loopback address such as http://localhost:3111. Clients refuse redirects.

<a id="workspaces"></a>

## Teams, cloud agents and scheduled bots

A developer can save a decision privately, share a separate copy with a team, and let a bot read that team’s decisions without handing it the daemon secret. [Provision a workspace token](by-subject/agentmemory/docs/agentmemory-docs-workspaces.md) for each client. These examples use features on main. Build from source if your installed server or shim lacks workspace support.

| Client | Connection | First check |
| --- | --- | --- |
| Cloud agent with Streamable HTTP | /agentmemory/workspace/mcp and its own bearer token | List tools, then call workspace_search in an authorized project. |
| Local stdio agent | Set AGENTMEMORY_URL and AGENTMEMORY_WORKSPACE_TOKEN in its MCP process. | Check for workspace_* tools. This mode disables personal tools and local fallback. |
| Bot or service in any language | POST /agentmemory/workspace with its own bearer token | Use op: "search" or [claim a scheduled job](by-subject/agentmemory/docs/agentmemory-docs-workspaces.md). |

For example, a client with read access to team atlas can call workspace_search with the following arguments.

```json
{"team":"atlas","project":"release","query":"billing decision","limit":3}
```

Omit team to search the token owner’s private records. Keep project stable across machines. For remote clients use HTTPS and expose only the required workspace endpoints. Workspace records are separate from personal memory_* records. A scheduler runs the bot, which checks its lease before acting and records progress for the next worker. See the [workspace guide](by-subject/agentmemory/docs/agentmemory-docs-workspaces.md) and [workspace skill](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/agentmemory-workspaces/SKILL.md).
