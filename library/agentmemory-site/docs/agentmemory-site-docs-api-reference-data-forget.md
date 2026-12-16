---
title: "Delete memories or observations"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/api-reference/data/forget.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Delete memories or observations."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-api-reference-data-forget-2.md
---

# Delete memories or observations

> Source: https://www.agent-memory.dev/docs/api-reference/data/forget.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Delete memories or observations.

> Delete one memory, specific observations, or a whole session and its observations. Each deletion is recorded in the audit trail.

The response counts only real deletions: absent IDs come back in notFound and failed deletes in failed and failures, with success: false when anything failed. See [Governance](by-subject/agentmemory-site/docs/agentmemory-site-docs-governance.md) for retention and bulk deletion.
