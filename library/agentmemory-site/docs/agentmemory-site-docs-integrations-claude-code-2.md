---
title: "Claude Code: Alternative: connect"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/claude-code.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Claude Code: Alternative: connect."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-claude-code.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-claude-code-3.md
---

# Claude Code

> Source: https://www.agent-memory.dev/docs/integrations/claude-code.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Claude Code: Alternative: connect.

## Alternative: connect

```bash theme={"dark"}
npx @agentmemory/agentmemory connect claude-code --with-hooks
```

The adapter detects ~/.claude/, backs up ~/.claude.json to ~/.agentmemory/backups/, then merges this entry and verifies it after writing:

```json ~/.claude.json theme={"dark"}
{
  "mcpServers": {
    "agentmemory": {
      "command": "npx",
      "args": ["-y", "@agentmemory/mcp"],
      "env": {
        "AGENTMEMORY_URL": "${AGENTMEMORY_URL:-http://localhost:3111}",
        "AGENTMEMORY_SECRET": "${AGENTMEMORY_SECRET:-}",
        "AGENTMEMORY_TOOLS": "${AGENTMEMORY_TOOLS:-all}"
      }
    }
  }
}
```

The ${VAR:-default} form matters: Claude Code fails to parse an MCP entry whose required env var is unset and has no default, and would silently drop the server. With defaults, one wired entry serves both local and remote deployments.

### What --with-hooks writes

--with-hooks merges the bundled hook manifest into the top-level hooks field of ~/.claude/settings.json, with ${CLAUDE_PLUGIN_ROOT} resolved to the absolute path of the installed package's plugin/ directory. It runs even when MCP is already wired, so you can add hooks later without --force.

Twelve events fire: SessionStart, UserPromptSubmit, PreToolUse (matcher Edit|Write|Read|Glob|Grep), PostToolUse, PostToolUseFailure, PreCompact, SubagentStart, SubagentStop, Notification, TaskCompleted, Stop, SessionEnd. Each posts to the REST API on 3111, so every prompt, tool call, failure, and session boundary lands as an observation.

Re-installs strip only entries whose command points under the bundled scripts/ directory; your own hook entries survive.

> [!WARNING]
>
> The merged hook entries reference absolute paths that embed the installed agentmemory version. Re-run agentmemory connect claude-code --with-hooks after every agentmemory upgrade to refresh them, or the hooks silently break.

## Capture model

With hooks (plugin or --with-hooks), capture is automatic: no tool calls needed, everything routes through the lifecycle events above. MCP tools remain available for explicit recall and save. The CLAUDE_MEMORY_BRIDGE=true flag additionally mirrors your strongest memories into Claude Code's native MEMORY.md file; see [Exports](by-subject/agentmemory-site/docs/agentmemory-site-docs-exports.md).

Hooks skip agentmemory's own tools. PostToolUse never captures memory_* MCP calls or the toolsearch, listmcpresources, and fetchmcpresource calls, so recalling or saving memory does not generate observations about itself.

Capture filters. These scope what PostToolUse and PreCompact record, set on the server:

| Variable | Effect |
| - | - |
| AGENTMEMORY_CAPTURE_ALLOW | Comma or space separated tool names or globs; only matching tools are captured |
| AGENTMEMORY_CAPTURE_DENY | Extra names or globs to skip, added to the memory_* defaults above |
| AGENTMEMORY_CAPTURE_OUTPUT_MAX | Max characters of tool output kept per observation (default 8000) |
| AGENTMEMORY_PRE_COMPACT_BUDGET | Token budget for the PreCompact context summary (default 1500, 0 disables it). PreCompact prints that summary only when AGENTMEMORY_INJECT_CONTEXT=true |

SessionStart context uses the structured hook contract. When the hook input names the SessionStart event, the hook answers with hookSpecificOutput.additionalContext instead of plain stdout text, matching how Claude Code expects session-start output.

Offline spool. If the server is down, times out, or returns a 5xx, hooks keep the observation in a bounded local spool under the data directory instead of losing it. The spool drains automatically at the next server start and the next hook call that reaches it; agentmemory capture --drain or POST /agentmemory/capture/drain trigger it by hand. Captures for a remote http:// URL are dropped, never spooled, so they cannot be sent over plain HTTP later.
