---
title: "agentmemory README: 54 Tools"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: 54 Tools."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-21.md
  - by-subject/agentmemory/general/agentmemory-readme-23.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: 54 Tools.

## 54 Tools

The daemon advertises 48 tools by default. Set AGENTMEMORY_SLOTS=true on the daemon to include memory_slot_* tools in AGENTMEMORY_TOOLS=all. Select AGENTMEMORY_TOOLS=core for 9 essentials (memory_save, memory_recall, memory_consolidate, memory_smart_search, memory_sessions, memory_diagnose, memory_lesson_save, memory_lesson_recall, memory_reflect). Restart the daemon and reconnect the host after changes.

<details>
<summary>Base tools (14)</summary>

| Tool | Description |
|------|-------------|
| memory_recall | Search saved memories, captured observations or both |
| memory_compress_file | Compress markdown files while preserving structure |
| memory_save | Save an insight, decision, or pattern |
| memory_file_history | Past observations about specific files |
| memory_patterns | Detect recurring patterns |
| memory_sessions | List recent sessions |
| memory_smart_search | Hybrid semantic + keyword search |
| memory_vision_search | Search image observations |
| memory_timeline | Chronological observations |
| memory_profile | Project profile (concepts, files, patterns) |
| memory_export | Export memory data, in pages or selected collections on a large store |
| memory_relations | Query relationship graph |
| memory_commit_lookup | Sessions behind a git commit |
| memory_commits | Commits recorded for a session |

</details>

memory_save accepts concepts and files as comma-separated strings or arrays of strings. Use sourceObservationIds (an array) to attach observation provenance and ttlDays (a positive number of days, including fractions) to set expiry. Invalid lists, non-positive TTLs and unrepresentable expiry dates are rejected. These fields also work through POST /agentmemory/remember and standalone MCP. In the standalone local fallback, expired memories are pruned during recall, smart search and export, with a deletion audit entry.

<details>
<summary>Selected extended tools</summary>

## 54 Tools (cont. 1)

| Tool | Description |
|------|-------------|
| memory_graph_query | Knowledge graph traversal |
| memory_consolidate | Run 4-tier consolidation |
| memory_claude_bridge_sync | Read MEMORY.md or create a project export, preserving existing files |
| memory_team_share | Share with team members |
| memory_team_feed | Recent shared items |
| memory_audit | Audit trail of operations |
| memory_governance_delete | Delete selected saved memories with an audit trail |
| memory_snapshot_create | Git-versioned snapshot; state read failures return an error instead of saving an incomplete snapshot |
| memory_action_create | Create work items with dependencies |
| memory_action_update | Update action status |
| memory_frontier | Unblocked actions ranked by priority |
| memory_next | Single most important next action |
| memory_lease | Exclusive action leases (multi-agent) |
| memory_routine_run | Instantiate workflow routines |
| memory_signal_send | Inter-agent messaging |
| memory_signal_read | Read messages with receipts |
| memory_checkpoint | External condition gates |
| memory_mesh_sync | P2P sync between instances |
| memory_sentinel_create | Event-driven watchers |
| memory_sentinel_trigger | Fire sentinels externally |
| memory_sketch_create | Ephemeral action graphs |
| memory_sketch_promote | Promote to permanent |
| memory_crystallize | Compact action chains |
| memory_diagnose | Health checks |
| memory_heal | Auto-fix stuck state |
| memory_facet_tag | Dimension:value tags |
| memory_facet_query | Query by facet tags |
| memory_verify | Trace provenance |

</details>

See the [generated MCP tool reference](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/agentmemory-mcp-tools/REFERENCE.md) for the full registry and arguments.

#### Memory slots

## 54 Tools (cont. 2)

Slots hold editable, size-limited notes such as tool guidelines or user preferences. Pinned notes can enter session context. Set AGENTMEMORY_SLOTS=true in the server's ~/.agentmemory/.env, keep AGENTMEMORY_TOOLS=all, restart and reconnect. Use memory_slot_list to check labels and size limits before editing. Automatic slot reflection requires the separate AGENTMEMORY_REFLECT=true setting.
