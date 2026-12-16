---
title: "Qwen Code"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/qwen.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Qwen Code."
relates_to:
---

# Qwen Code

> Source: https://www.agent-memory.dev/docs/integrations/qwen.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Qwen Code.

> Use the Qwen Code extension or configure MCP directly, with optional manual capture hooks.

The Qwen Code extension loads the bundled MCP bridge and project memory instructions. Manual hooks are optional.

## Setup

Run npx -y @agentmemory/agentmemory@latest in another terminal with Node.js 20 or newer. Keep the server running. Choose one of the following paths to avoid duplicate MCP entries. Neither enables automatic capture.

### Extension

Review the [extension manifest](https://github.com/rohitg00/agentmemory/blob/main/qwen-extension.json) before installing from main.

```bash theme={"dark"}
qwen extensions install https://github.com/rohitg00/agentmemory --ref main
qwen extensions list
qwen mcp list
```

To install a reviewed revision instead, use qwen extensions install . from a clean checkout without credentials, local data or dependencies. Select AgentMemory if prompted. Restart Qwen Code. [Verify a handoff](by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md).

### MCP only

```bash theme={"dark"}
npx -y @agentmemory/agentmemory@latest connect qwen
```

The adapter backs up ~/.qwen/settings.json before merging the MCP entry. Restart qwen, run qwen mcp list and [verify a handoff](by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md).

## What connect writes

```json ~/.qwen/settings.json theme={"dark"}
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

The adapter also writes a guideline to ~/.qwen/QWEN.md unless you pass --no-guidelines.

## Hooks (manual)

Qwen Code's hook payload is field-compatible with Claude Code's, so the bundled 12-hook scripts (SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, PostToolUseFailure, PreCompact, SubagentStart, SubagentStop, Notification, TaskCompleted, Stop, SessionEnd) work unmodified once wired through the hooks section of the same settings.json.

connect qwen does not install these automatically; --with-hooks has no effect for this adapter. To wire them by hand:

1. Open the bundled manifest at plugin/hooks/hooks.json inside the installed @agentmemory/agentmemory package.
2. Copy its hooks object into the hooks key of ~/.qwen/settings.json.
3. Replace every ${CLAUDE_PLUGIN_ROOT} placeholder with the absolute path to that package's plugin/ directory.

> [!WARNING]
>
> Paths resolved this way embed the installed agentmemory version. Re-do the substitution after upgrading agentmemory, or the hook commands point at a path that no longer exists.

## Guideline

Until hooks are wired by hand, Qwen Code only calls the memory tools when it decides to, so connect upserts a marked memory-usage block into the global ~/.qwen/QWEN.md, which Qwen injects into every session. The block tells the agent to recall at task start and save durable facts. Re-running connect qwen updates only the marked block; the rest of your QWEN.md is untouched. Skip with --no-guidelines.

## Troubleshooting

> [accordion] agentmemory does not appear among Qwen's MCP servers
>
> Qwen Code reads ~/.qwen/settings.json at startup. Exit and restart the CLI. If the entry is present but the server fails to spawn, run npx -y @agentmemory/mcp manually to surface the error.

> [accordion] Hooks fire without effect
>
> A hook pointed at a stale version path (after an agentmemory upgrade) fails silently from Qwen's perspective; it just never reaches the script. Re-copy the manifest and re-substitute ${CLAUDE_PLUGIN_ROOT} as described above.

Adapter source: src/cli/connect/qwen.ts (shared JSON adapter) and src/cli/connect/guidelines.ts. Hook manifest for manual wiring: plugin/hooks/hooks.json.
