---
title: "Continue"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/continue.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Continue."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-continue-2.md
---

# Continue

> Source: https://www.agent-memory.dev/docs/integrations/continue.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Continue.

> MCP wiring through config.yaml or legacy config.json, plus a project rule

Continue.dev v1+ prefers ~/.continue/config.yaml, with config.json kept only for compatibility and ignored once a yaml file exists. connect continue never rewrites an existing config.yaml, to preserve user comments and anchors; it only edits config.json or creates a fresh config.yaml when neither file exists.

## Setup

1. Start agentmemory

```bash theme={"dark"}
npx @agentmemory/agentmemory
```

2. Wire MCP

```bash theme={"dark"}
npx @agentmemory/agentmemory connect continue
```

See What connect writes below for which of the three cases applies to you.

3. Restart Continue

Reload the Continue extension or CLI so it re-reads its config.

4. Verify

Ask the agent to save something with memory_save, then confirm it is stored:

```bash theme={"dark"}
curl -X POST http://localhost:3111/agentmemory/smart-search \
  -H 'Content-Type: application/json' \
  -H "Authorization: Bearer $(cat ~/.agentmemory/secret)" \
  -d '{"query": "the fact you saved"}'
```

The bearer header reads the secret agentmemory generates into ~/.agentmemory/secret on first start when AGENTMEMORY_SECRET is unset; use your configured bearer value instead if you set one. Continue itself needs no header, since the MCP shim resolves the same secret from the environment, ~/.agentmemory/.env, or that file.

## What connect writes

connect continue branches on what already exists in ~/.continue/:

* config.yaml already exists: nothing is written. The adapter prints the exact block to paste under mcpServers: in your existing file (append the agentmemory entry to an existing mcpServers list rather than duplicating the key).

* Only legacy config.json exists: the entry is merged in place, after backing up the file. Continue's config.json uses array form for mcpServers, one object per server, not an object keyed by name:

  ```json ~/.continue/config.json theme={"dark"}
  {
    "mcpServers": [
      {
        "name": "agentmemory",
        "command": "npx",
        "args": ["-y", "@agentmemory/mcp"],
        "env": {
          "AGENTMEMORY_URL": "${AGENTMEMORY_URL:-http://localhost:3111}",
          "AGENTMEMORY_SECRET": "${AGENTMEMORY_SECRET:-}",
          "AGENTMEMORY_TOOLS": "${AGENTMEMORY_TOOLS:-all}"
        }
      }
    ]
  }
  ```

  An existing agentmemory entry is left alone unless you pass --force.

* Neither file exists: a fresh config.yaml is created from scratch, so there is no merge risk:

  ```yaml ~/.continue/config.yaml theme={"dark"}
  mcpServers:
    - name: agentmemory
      command: npx
      args:
        - "-y"
        - "@agentmemory/mcp"
      env:
        AGENTMEMORY_URL: "${AGENTMEMORY_URL:-http://localhost:3111}"
        AGENTMEMORY_SECRET: "${AGENTMEMORY_SECRET:-}"
        AGENTMEMORY_TOOLS: "${AGENTMEMORY_TOOLS:-all}"
  ```

## Guideline

Continue does not auto-read AGENTS.md, so connect writes a dedicated project rule at .continue/rules/00-agentmemory.md relative to the current directory, with no frontmatter. Because the guideline is project-scoped, run connect continue from inside each repository where you want it. Skip the write with --no-guidelines.

## Known limits

* config.yaml versus legacy config.json: connect only ever edits config.json, or creates config.yaml when neither file exists. If you already use config.yaml, merging the printed block is a manual step every time you re-run connect after upgrading agentmemory, since the adapter cannot tell whether your yaml already has the entry.
* Array, not object, form: Continue's mcpServers key in config.json is a list of {name, command, args, env} objects, unlike the object-keyed-by-name shape most other MCP hosts use.
