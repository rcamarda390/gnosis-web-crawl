---
title: "Zed"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/zed.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Zed."
relates_to:
---

# Zed

> Source: https://www.agent-memory.dev/docs/integrations/zed.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Zed.

> MCP wiring under context_servers, Zed's own key for MCP

Zed stores MCP servers under context_servers, not the usual mcpServers, and its config lives at the XDG path even on macOS.

## Setup

1. Start agentmemory

```bash theme={"dark"}
npx @agentmemory/agentmemory
```

2. Wire MCP

```bash theme={"dark"}
npx @agentmemory/agentmemory connect zed
```

The adapter detects ~/.config/zed/ (Zed uses this XDG path on every platform, including macOS; ~/Library/Application Support/Zed/ only holds runtime data such as the database and cached language servers, not config), backs up settings.json, parses it even with comments or trailing commas while keeping existing settings, merges the entry under context_servers, and verifies it after writing (comments are not written back, and the backup preserves the original).

3. Restart Zed

Restart Zed so the new context server loads.

4. Verify

Ask the agent to save a fact with memory_save, then:

```bash theme={"dark"}
curl -X POST http://localhost:3111/agentmemory/smart-search \
  -H "Authorization: Bearer $(cat ~/.agentmemory/secret)" \
  -H 'Content-Type: application/json' \
  -d '{"query": "the fact you saved"}'
```

## What connect writes

```json ~/.config/zed/settings.json theme={"dark"}
{
  "context_servers": {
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

> [!NOTE]
>
> A remote MCP server in Zed uses {"url": "..."} in place of command/args. Use that shape if agentmemory's MCP shim runs behind an HTTP endpoint instead of locally via npx.

## Capture model

Zed is MCP-only, like Warp: no lifecycle hooks fire, so the agent must call memory_recall / memory_save itself. connect upserts a marked memory-usage block into the global ~/.config/zed/AGENTS.md, which Zed reads as its global rules file, so every session gets recall-and-save instructions without a project-level file. Re-running connect updates only the marked block. Skip with --no-guidelines.

## Troubleshooting

> [accordion] agentmemory doesn't appear as a context server
>
> Zed reads settings.json at startup, so restart it. Confirm the entry landed under context_servers, not mcpServers; Zed ignores a plain mcpServers block.

> [accordion] npx skills add doesn't install the skills for Zed
>
> The skills CLI doesn't cover Zed v1.3.x and below yet. Drop the 17 SKILL.md files under Zed's native skill directory by hand instead; the same SKILL.md format works everywhere.

Adapter source: src/cli/connect/zed.ts (shared JSON adapter).
