---
title: "Quickstart: Quickstart (continued 2)"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/quickstart.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Quickstart: Quickstart (continued 2)."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-quickstart.md
---

# Quickstart

> Source: https://www.agent-memory.dev/docs/quickstart.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Quickstart: Quickstart (continued 2).

## Quickstart (continued 2)

> [tab] Pi and OMP
>
> ```text theme={"dark"}
> Use memory_search to search for "idempotency key".
> Show the stored decision and its memory ID.
> ```

The result should contain the sentence you saved and the same ID. An empty result list is not a successful verification. Check the project value, connection, and [recall settings](by-subject/agentmemory-site/docs/agentmemory-site-docs-recall.md) if it is missing.

Open [the local viewer](http://localhost:3113) to inspect the record. This verifies explicit save and recall; to verify automatic capture, follow your integration's guide and check that a new tool event appears in Sessions.

## Next steps

> [card] [Keep project context](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-project-context.md)
>
> Use your real project's existing identifier instead of the example payments-api.

> [card] [Add embeddings](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md)
>
> Add local or remote embeddings for semantic similarity. Keyword search already works without them.

> [card] [Turn on LLM summaries](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md)
>
> Choose a provider with AGENTMEMORY_LLM_PROVIDER next to its key. LLM-written observation compression also needs AGENTMEMORY_AUTO_COMPRESS=true. A key alone sends nothing.

> [card] [Stop the runtime](by-subject/agentmemory-site/docs/agentmemory-site-docs-durability.md)
>
> Run npx -y @agentmemory/agentmemory@latest stop when finished. Saved data is preserved.
