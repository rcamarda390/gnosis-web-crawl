---
title: "Smart search"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/api-reference/search/smart-search.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Smart search."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-api-reference-search-smart-search-2.md
---

# Smart search

> Source: https://www.agent-memory.dev/docs/api-reference/search/smart-search.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Smart search.

> Compact hybrid search with progressive disclosure. Expand selected results by ID.

This is the REST form of the memory_smart_search MCP tool. It does not take the format or token_budget options of [Search memory](by-subject/agentmemory-site/docs/agentmemory-site-docs-api-reference-search-search.md). Pass expandIds to fetch full records for results you want to read.

Send either a nonblank query or a nonempty expandIds array. A request with neither returns 400 query or expandIds is required.

```bash Search theme={"dark"}
curl -X POST http://localhost:3111/agentmemory/smart-search \
  -H "Authorization: Bearer $AGENTMEMORY_SECRET" \
  -H "Content-Type: application/json" \
  -d '{"query":"idempotency key","project":"payments-api","limit":5}'
```

```bash Expand results theme={"dark"}
curl -X POST http://localhost:3111/agentmemory/smart-search \
  -H "Authorization: Bearer $AGENTMEMORY_SECRET" \
  -H "Content-Type: application/json" \
  -d '{"expandIds":["mem_replace_with_id"]}'
```
