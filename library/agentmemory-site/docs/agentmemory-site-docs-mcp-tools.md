---
title: "MCP tools"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/mcp-tools.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use MCP tools."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools-2.md
---

# MCP tools

> Source: https://www.agent-memory.dev/docs/mcp-tools.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP tools.

> The 54-entry daemon registry, grouped by what the tools do

Descriptions below are the registry text the agent sees (src/mcp/tools-registry.ts). AGENTMEMORY_TOOLS=core trims the surface to 9 essentials: memory_save, memory_recall, memory_consolidate, memory_smart_search, memory_sessions, memory_diagnose, memory_lesson_save, memory_lesson_recall, memory_reflect.

The six memory_slot_* tools appear only when AGENTMEMORY_SLOTS=true. With slots off they are left out of tools/list, and a direct call returns the same 503 Memory slots not enabled response as the REST slot endpoints.

The daemon also exposes six resources and three prompts through Streamable HTTP and the bundled plugin bridge. The published @agentmemory/mcp stdio shim advertises tools only; see [MCP transports and fallback](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-other-mcp-clients.md).

Every tool carries MCP annotations so clients can decide what needs confirmation. Search, list, and recall tools are marked readOnlyHint. These tools are marked destructiveHint because they overwrite or delete data: memory_action_update, memory_compress_file, memory_claude_bridge_sync, memory_governance_delete, memory_heal, memory_lesson_delete, memory_obsidian_export, memory_slot_replace, and memory_slot_delete. memory_mesh_sync is marked openWorldHint because it talks to other agentmemory servers.

## Recall and save

| Tool | Description |
| - | - |
| memory_recall | Search past session observations for relevant context. Use when you need to recall what happened in previous sessions, find past decisions, or look up how a file was modified before. |
| memory_smart_search | Hybrid semantic+keyword search with progressive disclosure. |
| memory_save | Explicitly save an important insight, decision, or pattern to long-term memory. |
| memory_timeline | Chronological observations around an anchor point. |
| memory_file_history | Get past observations about specific files. |
| memory_patterns | Detect recurring patterns across sessions. |
| memory_vision_search | Cross-modal image search via CLIP embeddings. Pass queryText to find screenshots matching a description, or queryImageBase64/queryImageRef to find similar images. Requires AGENTMEMORY\_IMAGE\_EMBEDDINGS=true. |
| memory_compress_file | Compress a markdown file to reduce token usage while preserving headings, URLs, and code blocks. Creates a .original.md backup before writing. |
| memory_verify | Verify a memory or observation by tracing its citation chain back to source observations and session context. Returns provenance information including confidence scores. |
| memory_consolidate | Run the 4-tier memory consolidation pipeline (working -> episodic -> semantic -> procedural). |
| memory_slot_list | List all memory slots (pinned + project + global). Slots are editable, size-limited memory units the agent can read and modify across sessions. |
| memory_slot_get | Read a single slot by label. |
| memory_slot_create | Create a new slot. Reject if a slot with the same label already exists. |
| memory_slot_append | Append text to an existing slot. Fails with 413 if the append would exceed the slot's sizeLimit; the agent must compact via memory\_slot\_replace first. |
| memory_slot_replace | Replace slot content in place. Fails if content exceeds sizeLimit. |

## Recall and save (cont. 1)

| Tool | Description |
| - | - |
| memory_slot_delete | Delete a slot. Seeded default slots can be deleted unless marked readOnly. |

memory_patterns takes an optional limit: the most recent sessions to scan, default 50, max 500.
