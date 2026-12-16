---
title: "Cline"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/cline.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Cline."
relates_to:
---

# Cline

> Source: https://www.agent-memory.dev/docs/integrations/cline.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Cline.

> MCP wiring through ~/.cline/mcp.json plus a project rule file

connect cline targets Cline's standalone CLI surface, which keeps its MCP config in a plain JSON file. The VS Code extension manages MCP through its own settings UI instead of a file connect can write, so those users wire the same block by hand.

## Setup

1. Start agentmemory

```bash theme={"dark"}
npx @agentmemory/agentmemory
```

2. Wire MCP

```bash theme={"dark"}
npx @agentmemory/agentmemory connect cline
```

The adapter detects ~/.cline/, backs up mcp.json, merges the entry, and verifies it after writing.

3. Restart Cline

Start a new Cline CLI session so it re-reads ~/.cline/mcp.json.

4. Verify

Ask the agent to save something with memory_save, then confirm it is stored:

```bash theme={"dark"}
curl -X POST http://localhost:3111/agentmemory/smart-search \
  -H 'Content-Type: application/json' \
  -H "Authorization: Bearer $(cat ~/.agentmemory/secret)" \
  -d '{"query": "the fact you saved"}'
```

The bearer header reads the secret agentmemory generates into ~/.agentmemory/secret on first start when AGENTMEMORY_SECRET is unset; skip it if you exported your own. Cline itself needs no header, since the MCP shim resolves the same secret from the environment, ~/.agentmemory/.env, or that file.

## What connect writes

```json ~/.cline/mcp.json theme={"dark"}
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

Cline's schema also accepts optional disabled and autoApprove fields on an entry; connect does not set either, so add them by hand if you want to auto-approve agentmemory's tool calls.

## Guideline

Cline has no global rules file that connect can safely write to (its UI-managed global rules live under a non-standard path), so connect writes a dedicated project rule instead, at .clinerules/agentmemory.md relative to the current directory. The file has no frontmatter, which Cline treats as always active. Because the guideline is project-scoped, run connect cline from inside each repository where you want it. Skip the write with --no-guidelines.

## Known limits

* VS Code extension: there is no file connect can write for the extension. Paste the same block above through Cline Settings, MCP Servers, Edit JSON.
* Cline forks: the same mcpServers block also works for Roo Code and Kilo Code, but the cline adapter only targets Cline's own ~/.cline/mcp.json and .clinerules/ paths.

## Troubleshooting

> [accordion] agentmemory does not appear in Cline's server list
>
> Cline's CLI reads ~/.cline/mcp.json at startup. Start a new session. If you are using the VS Code extension, the CLI's connect output does not apply; paste the block through the Settings UI instead.

> [accordion] Guideline file missing from a repo
>
> connect cline writes .clinerules/agentmemory.md relative to the directory you ran it from. Re-run it from inside each project where you want the guideline, or copy the file manually.

Adapter source: src/cli/connect/cline.ts (shared JSON adapter) and src/cli/connect/guidelines.ts.
