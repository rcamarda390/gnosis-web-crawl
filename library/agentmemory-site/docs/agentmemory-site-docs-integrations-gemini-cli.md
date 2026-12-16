---
title: "Gemini CLI"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/gemini-cli.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Gemini CLI."
relates_to:
---

# Gemini CLI

> Source: https://www.agent-memory.dev/docs/integrations/gemini-cli.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Gemini CLI.

> Install the legacy Gemini CLI extension or connect MCP directly for explicit save and recall.

This guide covers the legacy gemini command. If you run agy, follow the [Antigravity guide](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-antigravity.md).

## Setup

Run npx -y @agentmemory/agentmemory@latest in another terminal with Node.js 20 or newer. Keep the server running. Choose one of the following paths to avoid duplicate MCP entries. Neither enables automatic capture.

### Extension

Review the [extension manifest](https://github.com/rohitg00/agentmemory/blob/main/gemini-extension.json) before installing from main.

```bash theme={"dark"}
gemini extensions install https://github.com/rohitg00/agentmemory --ref main
gemini extensions list
gemini mcp list
```

To install a reviewed revision instead, use gemini extensions install . from a clean checkout without credentials, local data or dependencies. Restart Gemini CLI and confirm that /mcp lists AgentMemory. [Verify a handoff](by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md).

### MCP only

```bash theme={"dark"}
npx -y @agentmemory/agentmemory@latest connect gemini-cli
```

The adapter backs up ~/.gemini/settings.json before merging the MCP entry. Restart gemini, run gemini mcp list and [verify a handoff](by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md).

## What connect writes

```json ~/.gemini/settings.json theme={"dark"}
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

> [!NOTE]
>
> When AGENTMEMORY_SECRET is unset, agentmemory generates one into ~/.agentmemory/secret on first start. The ${AGENTMEMORY_SECRET:-} placeholder above needs no manual value: the MCP shim resolves that generated secret itself for this loopback URL, the same way the CLI does. Set an explicit AGENTMEMORY_SECRET to use your own; see [security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md).

## Capture model

Both paths rely on explicit tool calls. With the MCP-only setup, connect writes a marked memory-usage block into the global ~/.gemini/GEMINI.md, which Gemini injects into every session. The block tells the agent to recall at task start and save durable facts. Re-running connect updates only the marked block; the rest of your GEMINI.md is untouched. Skip with --no-guidelines.

## Troubleshooting

> [accordion] /mcp does not list agentmemory
>
> Gemini reads settings.json at startup. Exit and restart the CLI. If the entry is present but the server fails to spawn, run npx -y @agentmemory/mcp manually to surface the error.

Adapter source: src/cli/connect/gemini-cli.ts (shared JSON adapter) and src/cli/connect/guidelines.ts.
