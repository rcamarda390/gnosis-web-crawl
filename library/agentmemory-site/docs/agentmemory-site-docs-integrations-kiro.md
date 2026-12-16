---
title: "Kiro"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/kiro.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Kiro."
relates_to:
---

# Kiro

> Source: https://www.agent-memory.dev/docs/integrations/kiro.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Kiro.

> MCP wiring through settings/mcp.json plus a steering file guideline

Kiro's MCP schema is the same mcpServers envelope Claude Code uses, so connect writes the standard block directly. Kiro has no lifecycle hooks for agentmemory to attach to, so the agent must call the tools itself; connect compensates with a steering file.

## Setup

1. Start agentmemory

```bash theme={"dark"}
npx @agentmemory/agentmemory
```

2. Wire MCP

```bash theme={"dark"}
npx @agentmemory/agentmemory connect kiro
```

The adapter detects ~/.kiro/, backs up settings/mcp.json, merges the entry, and verifies it after writing.

3. Restart Kiro

Open a new Kiro session (or reload the workspace) so it re-reads ~/.kiro/settings/mcp.json.

4. Verify

Ask the agent to save something with memory_save, then confirm it is stored:

```bash theme={"dark"}
curl -X POST http://localhost:3111/agentmemory/smart-search \
  -H 'Content-Type: application/json' \
  -H "Authorization: Bearer $(cat ~/.agentmemory/secret)" \
  -d '{"query": "the fact you saved"}'
```

The bearer header reads the secret agentmemory generates into ~/.agentmemory/secret on first start when AGENTMEMORY_SECRET is unset; skip it if you exported your own AGENTMEMORY_SECRET. Kiro itself needs no header, since the MCP shim resolves the same secret from the environment, ~/.agentmemory/.env, or that file.

## What connect writes

```json ~/.kiro/settings/mcp.json theme={"dark"}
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

This is the user-level config. Workspace-level overrides live in .kiro/settings/mcp.json next to your code; connect does not write that file, so add the same block there by hand when you want a per-project override.

## Guideline

Kiro reads AGENTS.md-style instructions through steering files, not a single global rules file. connect writes one at ~/.kiro/steering/agentmemory.md with inclusion: always frontmatter, so it loads in every session:

```md ~/.kiro/steering/agentmemory.md theme={"dark"}
---
inclusion: always
---

## Agent memory (agentmemory)
...
```

The body tells the agent to call memory_recall (or memory_smart_search) at the start of a task and memory_save when it learns something durable. Unlike the marked-block guidelines written into a shared file for other agents, this steering file is owned entirely by agentmemory: every connect kiro run rewrites it in full rather than merging into surrounding content. Skip the write with --no-guidelines.

## Troubleshooting

> [accordion] agentmemory does not appear among Kiro's MCP servers
>
> Kiro reads ~/.kiro/settings/mcp.json at startup. Open a new session. If a workspace-level .kiro/settings/mcp.json exists in the repo, it overrides the user-level file for that workspace; add the entry there too.

> [accordion] Steering file lost my edits after an upgrade
>
> connect kiro rewrites ~/.kiro/steering/agentmemory.md in full on every run (it is a dedicated file, not a merged block). Keep any custom steering notes in a separate file.

Adapter source: src/cli/connect/kiro.ts (shared JSON adapter) and src/cli/connect/guidelines.ts.
