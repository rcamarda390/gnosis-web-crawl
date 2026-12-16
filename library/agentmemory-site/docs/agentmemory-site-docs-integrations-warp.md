---
title: "Warp"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/warp.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Warp."
relates_to:
---

# Warp

> Source: https://www.agent-memory.dev/docs/integrations/warp.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Warp.

> MCP wiring through .mcp.json, plus auto-discovered Claude Code skills

Warp has no lifecycle hooks and no global rules file, so connect wires the MCP server and falls back to a project-level guideline to keep the agent calling the tools on its own.

## Setup

1. Start agentmemory

```bash theme={"dark"}
npx @agentmemory/agentmemory
```

2. Wire MCP

```bash theme={"dark"}
npx @agentmemory/agentmemory connect warp
```

The adapter detects ~/.warp/, backs up .mcp.json, merges the entry, and verifies it after writing.

3. Restart Warp

Restart Warp so the new entry loads.

4. Verify

Ask the agent to save a fact with memory_save, then:

```bash theme={"dark"}
curl -X POST http://localhost:3111/agentmemory/smart-search \
  -H "Authorization: Bearer $(cat ~/.agentmemory/secret)" \
  -H 'Content-Type: application/json' \
  -d '{"query": "the fact you saved"}'
```

## What connect writes

```json ~/.warp/.mcp.json theme={"dark"}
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

## Capture model

Warp is MCP-only: no lifecycle hooks fire, so the agent must call the tools itself. connect therefore upserts a marked memory-usage block into the project's AGENTS.md, since Warp's own Rules are managed through its UI and have no global file to write to. The block tells the agent to recall at task start and save durable facts. Re-running connect updates only the marked block; the rest of the file is untouched. Skip with --no-guidelines.

## Skills in the slash-command palette

Warp separately auto-discovers skills from .claude/skills/. Once the Claude Code plugin is installed, agentmemory's 8 action skills (remember, recall, recap, handoff, forget, commit-context, commit-history, session-history) appear directly in Warp's slash-command palette, giving the agent explicit commands instead of relying on the written guideline alone.

## Troubleshooting

> [accordion] agentmemory doesn't appear as an available MCP server
>
> Warp reads .mcp.json at startup. Restart Warp. If the entry is present but the server fails to spawn, run npx -y @agentmemory/mcp manually to surface the error.

> [accordion] Skills don't show up in the slash-command palette
>
> Skill auto-discovery reads .claude/skills/, which the Claude Code plugin installs, not the connect warp MCP wiring. Install the skills separately: npx skills add rohitg00/agentmemory -y -a warp.

Adapter source: src/cli/connect/warp.ts (shared JSON adapter).
