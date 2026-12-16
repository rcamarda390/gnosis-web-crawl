---
title: "Export data"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/api-reference/data/export.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Export data."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-api-reference-data-export-2.md
---

# Export data

> Source: https://www.agent-memory.dev/docs/api-reference/data/export.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Export data.

> Export memory data as JSON, with pagination for large stores.

When the export is too large, the route returns 413 with oversized, bytes, limitBytes, and stoppedAt instead of a partial 200. See [Exports](by-subject/agentmemory-site/docs/agentmemory-site-docs-exports.md) for other formats and [Move between machines](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-move-between-machines.md) for a full transfer.
