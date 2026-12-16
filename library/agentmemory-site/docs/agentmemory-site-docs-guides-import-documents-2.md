---
title: "Import documents: Things to know"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/guides/import-documents.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Import documents: Things to know."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-import-documents.md
---

# Import documents

> Source: https://www.agent-memory.dev/docs/guides/import-documents.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Import documents: Things to know.

## Things to know

\* \*\*Similar chunks can replace each other.\*\* A save replaces a latest memory in the same project when the word overlap is above 0.7. Two near-identical sections can therefore leave only one memory. The part label in each chunk adds a little difference. See [Update and delete memories](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-update-memories.md).
\* \*\*Search finds chunks by keyword at once.\*\* Each save goes into the keyword index. With an embedding provider, the chunk also gets a vector.
\* \*\*To undo an import,\*\* delete the returned ids with memory\_governance\_delete or POST /agentmemory/forget. The script prints each id.
