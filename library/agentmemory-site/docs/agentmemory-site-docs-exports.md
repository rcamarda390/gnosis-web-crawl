---
title: "Exports"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/exports.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Exports."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-exports-2.md
---

# Exports

> Source: https://www.agent-memory.dev/docs/exports.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Exports.

> JSON export and import, Obsidian vault, Claude Code bridge, snapshots

> [!NOTE]
>
> agentmemory exports its own JSON format and an Obsidian vault of Markdown files. It has no Notion integration, and it does not read or write other memory interchange formats such as OKF. The Obsidian export is one-way: edits in the vault are not read back.

## JSON export and import

memory_export (GET /agentmemory/export) returns sessions, observations, memories, summaries, and profiles as one JSON document; maxSessions and offset paginate large stores. A store too large to assemble in one response is refused instead of truncated: the call returns 413 with { success: false, error, oversized: true, bytes, limitBytes, stoppedAt }, where stoppedAt names the collection it was building when it hit the transport limit. Page through with maxSessions and offset instead of raising the limit.

POST /agentmemory/import restores an export with a strategy:

| Strategy | Behavior |
| - | - |
| merge (default) | Write everything, overwriting records with matching ids |
| replace | Clear the target scopes first, then write |
| skip | Keep existing records, write only new ids |

Imported records get the import provenance channel and are indexed into BM25 synchronously with vector embeddings enqueued in batches, so they surface in search without a restart.

Endpoints that take a file path instead of a JSON body (/compress-file, /replay/import-jsonl, /graph/import-graphify) resolve symlinks and only accept paths inside the data directory, ~/.agentmemory, or a directory listed in AGENTMEMORY_IMPORT_ROOT (separate several with :, or ; on Windows). /replay/import-jsonl also keeps its default ~/.claude/projects.

## Import a Graphify graph

Use POST /agentmemory/graph/import-graphify to merge a Graphify JSON export into the knowledge graph without enabling LLM graph extraction. The path must exist on the server under one of the allowed roots above. For example, copy graphify-out/graph.json into ~/.agentmemory on the server, then run:

```bash theme={"dark"}
curl -fsS http://localhost:3111/agentmemory/graph/import-graphify \
  -H "Authorization: Bearer ${AGENTMEMORY_SECRET:-$(cat "$HOME/.agentmemory/secret")}" \
  -H "Content-Type: application/json" \
  -d '{"path":"~/.agentmemory/graph.json"}'
```

Use the configured bearer secret if you set one. Check the response's success and truncated fields. Graphify confidence maps to edge weight; re-importing after a Graphify update merges the graph rather than duplicating it.

## Moving data between backends

Switching AGENTMEMORY_STATE_BACKEND between file and redis starts the new backend from an empty store; nothing copies data across automatically. Export from the backend you're leaving with GET /agentmemory/export (?maxSessions= and ?offset= to chunk a large store across calls), switch the backend and restart, then replay the export with POST /agentmemory/import and strategy: "merge".
