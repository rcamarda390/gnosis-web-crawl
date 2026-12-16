---
title: "Search memory"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/api-reference/search/search.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Search memory."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-api-reference-search-search-2.md
---

# Search memory

> Source: https://www.agent-memory.dev/docs/api-reference/search/search.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Search memory.

> Keyword and hybrid search over memories and observations, with output formats and a token budget.
This is the REST form of the memory\_recall MCP tool. Set targetLayer to memory for durable decisions, observation for raw session events, or leave the default all. Results return each match under results[].observation, for memories and observations alike. See [Recall](by-subject/agentmemory-site/docs/agentmemory-site-docs-recall.md) for ranking and context budgets.
