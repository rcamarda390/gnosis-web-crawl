---
title: "Cursor"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/cursor.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Cursor."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-cursor-2.md
---

# Cursor

> Source: https://www.agent-memory.dev/docs/integrations/cursor.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Cursor.

> Full plugin with auto-capture hooks and skills, or MCP-only wiring
Two install paths. The plugin is the recommended one: it registers 10 lifecycle hooks, all 18 skills, and the MCP server in one step, and works in both the Cursor IDE and the cursor-agent CLI. The connect path wires MCP only; capture is then tool-driven, steered by a project rule the connect command installs.

## Full plugin

\*\*1. Start agentmemory\*\*
```bash theme={"dark"}
npx @agentmemory/agentmemory
```
\*\*2. Install the plugin\*\*
From a repository checkout, run npm run build, then AGENTMEMORY\_URL=http://localhost:3111 node integrations/cursor/install-local.mjs (use your configured URL for another daemon). In Cursor, open Settings → Plugins → Add marketplace, select the repository root, enable AgentMemory, and reload the window. The manifest lives at .cursor-plugin/plugin.json. Keep one enabled AgentMemory plugin installation.
\*\*3. Configure variables (optional)\*\*
AGENTMEMORY\_URL and AGENTMEMORY\_SECRET are declared as plugin variables and managed in Cursor's plugin dashboard (Plugins → Configure). Leave them unset for local credential discovery. For a remote daemon, use HTTPS and an explicit credential.
\*\*4. Verify\*\*
Run any agent turn, then check the viewer at http://localhost:3113 — the session, your prompt, and each tool call should appear as observations.

## What the plugin registers

| Surface | Detail |
| - | - |
| Hooks | sessionStart, beforeSubmitPrompt, preToolUse, postToolUse, postToolUseFailure, preCompact, subagentStart, subagentStop, stop, sessionEnd; capture covers sessions, prompts, tool runs, failures, and subagents |
| Skills | All 18 skills, including the invocable /recall, /remember, /lesson set |
| MCP | The stdio @agentmemory/mcp shim, proxying the daemon's [enabled tools](by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools.md) when reachable |
| Context injection | With AGENTMEMORY\_INJECT\_CONTEXT=true on the daemon, session start receives recalled project context via Cursor's additional\_context channel |
preCompact delegates to the shared compaction hook. stop and sessionEnd run in bounded detached workers so finalization can continue after the parent hook returns. Native window-close delivery can still fail; stop captures the reply and schedules idle finalization.
Hooks share the same capture filters as Claude Code: AGENTMEMORY\_CAPTURE\_ALLOW, AGENTMEMORY\_CAPTURE\_DENY, AGENTMEMORY\_CAPTURE\_OUTPUT\_MAX (default 8000 characters), and AGENTMEMORY\_PRE\_COMPACT\_BUDGET all scope what postToolUse records on the server, and postToolUse never captures agentmemory's own memory\_\* tools.
> [!NOTE]
>
> Cursor's CLI print mode (cursor-agent -p) never fires the prompt-submit event, so the plugin backfills user prompts from the session transcript when the session ends. A per-session prompt ledger matches each back-filled prompt against what the live hook already captured, so it is stored once instead of twice; live prompts are never deduped by content, only through this ledger. Use AGENTMEMORY\_URL=http://localhost:3111 node integrations/cursor/verify-flow.mjs against the local running daemon to check built-hook delivery. This does not prove Cursor IDE window-close delivery.

## What the plugin registers (cont. 1)

| Surface | Detail |
| - | - |
After confirming plugin hooks run, use AGENTMEMORY\_URL=http://localhost:3111 node integrations/cursor/install-local.mjs --clear-user-hooks to back up and remove recognized older AgentMemory entries from ~/.cursor/hooks.json. This prevents two hook installations from capturing the same event.

## MCP only

\*\*1. Wire MCP\*\*
```bash theme={"dark"}
npx @agentmemory/agentmemory connect cursor
```
The adapter detects ~/.cursor/, backs up mcp.json, merges the entry, and verifies it after writing.
\*\*2. Restart Cursor\*\*
Restart Cursor, then check Settings, MCP: agentmemory should list its tools.
Without hooks there is no automatic capture: the agent calls memory\_recall and memory\_save itself, steered by the guideline rule connect installs. Prefer the plugin.
