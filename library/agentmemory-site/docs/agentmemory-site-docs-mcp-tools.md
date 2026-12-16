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
Descriptions below are the registry text the agent sees (src/mcp/tools-registry.ts). AGENTMEMORY\_TOOLS=core trims the surface to 9 essentials: memory\_save, memory\_recall, memory\_consolidate, memory\_smart\_search, memory\_sessions, memory\_diagnose, memory\_lesson\_save, memory\_lesson\_recall, memory\_reflect.
The six memory\_slot\_\* tools appear only when AGENTMEMORY\_SLOTS=true. With slots off they are left out of tools/list, and a direct call returns the same 503 Memory slots not enabled response as the REST slot endpoints.
The daemon also exposes six resources and three prompts through Streamable HTTP and the bundled plugin bridge. The published @agentmemory/mcp stdio shim advertises tools only; see [MCP transports and fallback](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-other-mcp-clients.md).
Every tool carries MCP annotations so clients can decide what needs confirmation. Search, list, and recall tools are marked readOnlyHint. These tools are marked destructiveHint because they overwrite or delete data: memory\_action\_update, memory\_compress\_file, memory\_claude\_bridge\_sync, memory\_governance\_delete, memory\_heal, memory\_lesson\_delete, memory\_obsidian\_export, memory\_slot\_replace, and memory\_slot\_delete. memory\_mesh\_sync is marked openWorldHint because it talks to other agentmemory servers.

## Recall and save

| Tool | Description |
| - | - |
| memory\_recall | Search past session observations for relevant context. Use when you need to recall what happened in previous sessions, find past decisions, or look up how a file was modified before. |
| memory\_smart\_search | Hybrid semantic+keyword search with progressive disclosure. |
| memory\_save | Explicitly save an important insight, decision, or pattern to long-term memory. |
| memory\_timeline | Chronological observations around an anchor point. |
| memory\_file\_history | Get past observations about specific files. |
| memory\_patterns | Detect recurring patterns across sessions. |
| memory\_vision\_search | Cross-modal image search via CLIP embeddings. Pass queryText to find screenshots matching a description, or queryImageBase64/queryImageRef to find similar images. Requires AGENTMEMORY\\_IMAGE\\_EMBEDDINGS=true. |
| memory\_compress\_file | Compress a markdown file to reduce token usage while preserving headings, URLs, and code blocks. Creates a .original.md backup before writing. |
| memory\_verify | Verify a memory or observation by tracing its citation chain back to source observations and session context. Returns provenance information including confidence scores. |
| memory\_consolidate | Run the 4-tier memory consolidation pipeline (working -> episodic -> semantic -> procedural). |
| memory\_slot\_list | List all memory slots (pinned + project + global). Slots are editable, size-limited memory units the agent can read and modify across sessions. |
| memory\_slot\_get | Read a single slot by label. |
| memory\_slot\_create | Create a new slot. Reject if a slot with the same label already exists. |
| memory\_slot\_append | Append text to an existing slot. Fails with 413 if the append would exceed the slot's sizeLimit; the agent must compact via memory\\_slot\\_replace first. |
| memory\_slot\_replace | Replace slot content in place. Fails if content exceeds sizeLimit. |

## Recall and save (cont. 1)

| Tool | Description |
| - | - |
| memory\_slot\_delete | Delete a slot. Seeded default slots can be deleted unless marked readOnly. |
memory\_patterns takes an optional limit: the most recent sessions to scan, default 50, max 500.
