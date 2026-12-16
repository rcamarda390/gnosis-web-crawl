---
title: "Build context"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/api-reference/search/context.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Build context."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-api-reference-search-context-2.md
---

# Build context

> Source: https://www.agent-memory.dev/docs/api-reference/search/context.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Build context.

> Build the context block for a session in a project, within an optional token budget.

[Start a session](by-subject/agentmemory-site/docs/agentmemory-site-docs-api-reference-sessions-start.md) returns the same context, because both routes call mem::context. Call this route when you build your own integration and need the context again later in a session.
