---
title: "agentmemory README: 54 Tools"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: 54 Tools."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-18.md
  - by-subject/agentmemory/general/agentmemory-readme-20.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: 54 Tools.

## 54 Tools

Three tool surfaces, smallest to largest: AGENTMEMORY_TOOLS=core trims visibility to 8 essentials (memory_save, memory_recall, memory_consolidate, memory_smart_search, memory_sessions, memory_diagnose, memory_lesson_save, memory_reflect); the base set below is the registry's 14 foundational tools; the default (AGENTMEMORY_TOOLS=all) exposes all 54, minus the 6 memory_slot_* tools until AGENTMEMORY_SLOTS=true.

<details>
<summary>Base tools (14)</summary>

| Tool | Description |
|------|-------------|
| memory_recall | Search past observations |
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

<details>
<summary>Extended tools (54 total, the default surface)</summary>

## 54 Tools (cont. 1)

| Tool | Description |
|------|-------------|
| memory_patterns | Detect recurring patterns |
| memory_timeline | Chronological observations |
| memory_relations | Query relationship graph |
| memory_graph_query | Knowledge graph traversal |
| memory_consolidate | Run 4-tier consolidation |
| memory_claude_bridge_sync | Read MEMORY.md or create a project export, preserving existing files |
| memory_team_share | Share with team members |
| memory_team_feed | Recent shared items |
| memory_audit | Audit trail of operations |
| memory_governance_delete | Delete with audit trail |
| memory_snapshot_create | Git-versioned snapshot |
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

## 6 Resources · 3 Prompts · 17 Skills

| Type | Name | Description |
|------|------|-------------|
| Resource | agentmemory://status | Health, session count, memory count |
| Resource | agentmemory://project/{name}/profile | Per-project intelligence |
| Resource | agentmemory://project/{name}/recent | Recent observations for a project |
| Resource | agentmemory://memories/latest | Latest 10 active memories |
| Resource | agentmemory://graph/stats | Knowledge graph statistics |
| Resource | agentmemory://team/{id}/profile | Shared team profile |
| Prompt | recall_context | Search + return context messages |
| Prompt | session_handoff | Handoff data between agents |
| Prompt | detect_patterns | Analyze recurring patterns |
| Skill | /recall | Search memory |
| Skill | /remember | Save to long-term memory |
| Skill | /session-history | Recent session summaries |
| Skill | /forget | Delete observations/sessions |

The table shows the four core skills. The full set is 9 invocable skills plus 8 reference skills; see the Native skills section above.
