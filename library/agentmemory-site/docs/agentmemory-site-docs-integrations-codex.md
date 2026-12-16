---
title: "Codex CLI"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/codex.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Codex CLI."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-codex-2.md
---

# Codex CLI

> Source: https://www.agent-memory.dev/docs/integrations/codex.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Codex CLI.

> TOML MCP wiring, the Codex plugin's bundled bridge, and hook trust
> [!NOTE]
>
> Agent Memory is listed in the [OpenAI plugin directory](https://chatgpt.com/plugins/plugins\_6ac50a1b89948191906ff15c72357972). The listing installs skills only. Follow the setup below to start agentmemory and wire its MCP server so the skills can call the memory tools.

## Setup

\*\*1. Start agentmemory\*\*
```bash theme={"dark"}
npx @agentmemory/agentmemory
```
\*\*2. Wire MCP\*\*
```bash theme={"dark"}
npx @agentmemory/agentmemory connect codex
```
The adapter detects ~/.codex/, backs up config.toml, and appends the server block. On Codex Desktop, add --with-hooks (see below).
\*\*3. Install the Codex plugin (recommended)\*\*
```bash theme={"dark"}
codex plugin marketplace add rohitg00/agentmemory
codex plugin add agentmemory@agentmemory
```
The plugin ships from the same plugin/ directory as the Claude Code plugin and registers the MCP server, 6 lifecycle hooks, and 18 skills.
\*\*4. Restart Codex\*\*
Codex picks up MCP servers on next launch.
\*\*5. Verify\*\*
```bash theme={"dark"}
codex mcp list
curl -H "Authorization: Bearer $(cat ~/.agentmemory/secret)" http://localhost:3111/agentmemory/health
```
codex mcp list should show agentmemory as enabled. Run one prompt, then check the Sessions tab at http://localhost:3113 for hook-captured observations — and if none appear, see the hook trust approval below.

## What connect writes

```toml ~/.codex/config.toml theme={"dark"}
[mcp\_servers.agentmemory]
command = "npx"
args = ["-y", "@agentmemory/mcp"]
[mcp\_servers.agentmemory.env]
AGENTMEMORY\_URL = "http://localhost:3111"
```
Re-running with --force strips the existing [mcp\_servers.agentmemory] block first and appends a fresh one, so the file never accumulates duplicates. The write is verified by re-reading the file.

## Capture model

The plugin registers 6 lifecycle hooks: SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, PreCompact, Stop. Codex's hook engine injects CLAUDE\_PLUGIN\_ROOT into hook subprocesses, so the same hook scripts run unmodified across Claude Code and Codex. Subagent, SessionEnd, Notification, TaskCompleted, and PostToolUseFailure events are Claude Code only and are not registered for Codex.
The plugin also registers 9 invocable skills (/recall, /remember, /session-history, /forget, /recap, /handoff, /lesson, /commit-context, /commit-history) plus 9 reference skills the agent loads on demand.

## The plugin's MCP bridge

The Codex plugin bundles a small stdio bridge that forwards tools, resources, and prompts to your running agentmemory daemon, sharing the same store as your Claude Code client. No npm download happens when the bridge starts. If the daemon is stopped or authentication fails, the bridge reports a visible connection error instead of falling back to an in-memory store, and it does not retry mutations automatically. Local credential files (~/.agentmemory/.env, ~/.agentmemory/secret) are read only for loopback URLs; a remote daemon needs an explicit host AGENTMEMORY\_SECRET and requires HTTPS once authenticated.
