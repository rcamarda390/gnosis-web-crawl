---
title: "Import documents: Request fields"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/guides/import-documents.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Import documents: Request fields."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-import-documents.md
---

# Import documents

> Source: https://www.agent-memory.dev/docs/guides/import-documents.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Import documents: Request fields.

## Request fields

POST /agentmemory/remember needs a bearer token and Content-Type: application/json. A success returns 201 with success: true and the saved memory.

| Field | Required | Value |
| - | - | - |
| content | Yes | The text to store. Must not be empty |
| type | No | pattern, preference, architecture, bug, workflow, or fact. Other values become fact |
| concepts | No | Array of strings, used as tags |
| files | No | Array of file paths |
| project | No | A non-empty project identifier. Use the same value your agents use; see [Keep project context](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-project-context.md) |
| ttlDays | No | Days until the auto-forget sweep deletes the memory |
| agentId | No | Tags the memory with an agent id |

## Things to know

* Similar chunks can replace each other. A save replaces a latest memory in the same project when the word overlap is above 0.7. Two near-identical sections can therefore leave only one memory. The part label in each chunk adds a little difference. See [Update and delete memories](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-update-memories.md).
* Search finds chunks by keyword at once. Each save goes into the keyword index. With an embedding provider, the chunk also gets a vector.
* To undo an import, delete the returned ids with memory_governance_delete or POST /agentmemory/forget. The script prints each id.
