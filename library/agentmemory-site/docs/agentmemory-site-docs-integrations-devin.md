---
title: "Devin"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/devin.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Devin."
relates_to:
---

# Devin

> Source: https://www.agent-memory.dev/docs/integrations/devin.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Devin.

> MCP plus native hooks for Devin CLI, and a custom MCP for cloud sessions
Devin has three surfaces and agentmemory wires two of them directly. Devin CLI runs on your machine, so it reaches the local memory server; Devin cloud sessions run on Cognition's infrastructure and need a network-reachable deployment.

## Devin CLI

\*\*1. Start agentmemory\*\*
```bash theme={"dark"}
npx @agentmemory/agentmemory
```
\*\*2. Wire MCP and hooks\*\*
```bash theme={"dark"}
npx @agentmemory/agentmemory connect devin --with-hooks
```
The adapter merges the MCP entry into the user config and installs six native auto-capture hooks. Existing hooks in that file are preserved.
\*\*3. Verify\*\*
```bash theme={"dark"}
devin mcp list
```
agentmemory should be listed. Inside devin, /hooks shows the loaded hooks and their source file.
### What connect installs
| Surface | Detail |
| - | - |
| MCP | mcpServers.agentmemory in ~/.config/devin/config.json (newer builds migrate it into mcp\_config.json on startup) |
| Hooks | SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, Stop, SessionEnd |
| Tool matchers | Devin's lowercase names (exec, edit, write, read, apply\_patch, grep, glob), not Claude Code's capitalized ones |
| Project attribution | Resolved from DEVIN\_PROJECT\_DIR, which Devin sets for every hook process |
| Context injection | With AGENTMEMORY\_INJECT\_CONTEXT=true, session start returns recalled context as hookSpecificOutput.additionalContext |
> [!NOTE]
>
> Devin CLI also reads Claude Code's config locations. If you have already run connect claude-code, agentmemory appears in devin mcp list without any Devin-specific wiring — but the Claude hook manifest's capitalized tool matchers (Edit|Write|Read) never match Devin's lowercase tool names, so run connect devin --with-hooks for capture that actually fires.

## Devin CLI plugin

The bundled plugin registers all 18 skills as /agentmemory: slash commands plus the MCP server:
```bash theme={"dark"}
git clone https://github.com/rohitg00/agentmemory
devin plugins install ./agentmemory/plugin
```
devin plugins info agentmemory lists the installed skills. The manifest lives at plugin/.devin-plugin/plugin.json. It passes AGENTMEMORY\_URL to the MCP server (default http://localhost:3111) and does not forward AGENTMEMORY\_SECRET from your environment. For a local server the MCP server reads the generated secret itself. For a remote server, use agentmemory connect devin or the cloud MCP setup below, which take the secret explicitly.
> [!WARNING]
>
> Devin plugin hooks cannot fire SessionStart or SessionEnd, so the plugin alone never registers or closes sessions. Pair it with connect devin --with-hooks for full lifecycle capture.

## Devin cloud sessions

Cloud sessions run on Cognition's machines, so localhost:3111 is unreachable. Host agentmemory first (see [Deployment](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md)), then add it as a custom MCP:
1. Settings → Connections → MCP servers → \*\*Add a custom MCP\*\*.
2. Transport \*\*STDIO\*\*, command npx, args -y @agentmemory/mcp@latest.
3. Environment variables: AGENTMEMORY\_URL pointing at your deployment, AGENTMEMORY\_SECRET for the bearer token (store it in Devin Secrets rather than inline), and AGENTMEMORY\_FORCE\_PROXY=1 so a connection failure cannot fall back to local storage.
4. Save, then \*\*Test listing tools\*\*. The list reflects the daemon's [tool mode and slot settings](by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools.md).
Use @latest in the args to avoid serving a stale cached copy of the shim.
