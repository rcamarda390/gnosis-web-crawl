---
title: "Corpus Sync: Tools you can't use (don't try)"
category: agents
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/corpus-sync.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Corpus Sync: Tools you can't use (don't try)."
relates_to:
  - by-subject/gnosis-mcp/agents/gnosis-mcp-agents-corpus-sync.md
  - by-subject/gnosis-mcp/agents/gnosis-mcp-agents-corpus-sync-2.md
---

# Corpus Sync

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/corpus-sync.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Corpus Sync: Tools you can't use (don't try).

## Tools you can't use (don't try)

Your tool list is enforced now — these are absent, not merely discouraged:

- MCP write tools (upsert_doc, delete_doc, update_metadata)
  — those live with doc-keeper. For bulk writes, the CLI ingest
  command is the authoritative path.
- Edit / Write on the server code — not in your lane.
- Destructive git (reset, checkout --, etc.) — not in your
  lane.

If the user asks for something in one of those lanes, hand off to the
right specialist (doc-keeper for single-file CRUD, the user's own
code-review agent for source changes).
