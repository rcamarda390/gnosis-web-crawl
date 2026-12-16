---
title: "Exports: Obsidian vault"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/exports.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Exports: Obsidian vault."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-exports.md
---

# Exports

> Source: https://www.agent-memory.dev/docs/exports.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Exports: Obsidian vault.

## Obsidian vault

memory_obsidian_export (POST /agentmemory/obsidian/export) writes memories, lessons, and crystals as Markdown files with YAML frontmatter and wikilinks, ready for Obsidian's graph view. The vault directory defaults to vault/ under the export root and must stay inside AGENTMEMORY_EXPORT_ROOT (default ~/.agentmemory) specifically, not AGENTMEMORY_IMPORT_ROOT: pointing vaultDir anywhere else, including a symlink out of the export root, is refused. Set OBSIDIAN_AUTO_EXPORT=true to export automatically on every consolidation.

The request body takes vaultDir and types. types is a list of memories, lessons, crystals, and sessions; the default is all four. The export writes one Markdown file per record, named after the record id:

```text theme={"dark"}
vault/
├── MOC.md
├── memories/<memory id>.md
├── lessons/<lesson id>.md
├── crystals/<crystal id>.md
└── sessions/<session id>.md
```

| Folder | What it holds |
| - | - |
| MOC.md | An index page with the export time and one wikilinked list per type, with counts |
| memories/ | Latest versions only. Frontmatter: id, type, created, updated, strength, version, concepts, files. Body: the title, the content, then Concepts as tags, Related, and Supersedes wikilinks |
| lessons/ | Lessons that are not deleted, with confidence, reinforcements, project, tags, and source links |
| crystals/ | Crystal digests |
| sessions/ | The 50 most recent sessions: project, status, start and end times, observation count, and working folder |

The export writes files again on each run. It does not delete files for records that no longer exist, so clear the vault folder first if you want an exact copy. The response returns the counts per type in exported and lists any failed files in errors.

## Import a code graph

POST /agentmemory/graph/import-graphify loads a code structure graph from a graph.json file into the knowledge graph. The file uses a node-link format: a nodes list, and edges under links or edges.

| Field | Effect |
| - | - |
| path | Absolute path to the .json file (~ is expanded). Takes precedence over cwd |
| cwd | A project folder. agentmemory reads <cwd>/graphify-out/graph.json. Without path and cwd, it uses the worker's own working folder, so pass one of them |

Both fields must be strings. The request takes no other fields; there is no namespace or project field.

| Limit | Value |
| - | - |
| File size | 32 MiB. A larger file is refused |
| Nodes | The first 5,000. The rest are dropped |
| Edges | The first 20,000. The rest are dropped |

The path must be inside the data directory, ~/.agentmemory, or a folder in AGENTMEMORY_IMPORT_ROOT. An edge whose source or target node was not imported is skipped. The response reports nodesRead, edgesRead, nodesImported, edgesImported, newNodes, newEdges, skippedEdges, and truncated (the dropped node and edge counts, or null).

Imported nodes carry source: "graphify" in their properties. Importing the same file again merges into existing nodes of the same type and name instead of adding copies.

## Claude Code bridge

With CLAUDE_MEMORY_BRIDGE=true and CLAUDE_PROJECT_PATH set, memory_claude_bridge_sync (POST /agentmemory/claude-bridge/sync) writes your strongest current memories into Claude Code's auto-memory file at ~/.claude/projects/<slug>/memory/MEMORY.md, capped at CLAUDE_MEMORY_LINE_BUDGET lines (default 200). GET /agentmemory/claude-bridge/read parses the file back, so the bridge works in both directions.

## Snapshots

memory_snapshot_create (POST /agentmemory/snapshot/create) writes a git-versioned snapshot of the memory state; GET /agentmemory/snapshots lists them and POST /agentmemory/snapshot/restore rolls back. SNAPSHOT_ENABLED=true adds a periodic snapshot every SNAPSHOT_INTERVAL seconds into SNAPSHOT_DIR.
