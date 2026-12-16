---
title: "Save and recall with the API: Save and find a decision (cont. 1)"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/guides/save-and-recall.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Save and recall with the API: Save and find a decision (cont. 1)."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-save-and-recall.md
---

# Save and recall with the API

> Source: https://www.agent-memory.dev/docs/guides/save-and-recall.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Save and recall with the API: Save and find a decision (cont. 1).

## Save and find a decision (cont. 1)

> [tab] JavaScript
>
> Save this as memory-example.mjs and run node memory-example.mjs in the terminal where you set the environment variables. It uses Node's built-in fetch.
>
> ```javascript theme={"dark"}
> import assert from 'node:assert/strict';
>
> const base = process.env.AGENTMEMORY_URL;
> const secret = process.env.AGENTMEMORY_SECRET;
> assert(base && secret, 'Set AGENTMEMORY_URL and AGENTMEMORY_SECRET');
>
> async function request(path, body) {
>   const response = await fetch(${base}/agentmemory/${path}, {
>     method: body ? 'POST' : 'GET',
>     redirect: 'error',
>     headers: {
>       Authorization: Bearer ${secret},
>       ...(body && { 'Content-Type': 'application/json' }),
>     },
>     ...(body && { body: JSON.stringify(body) }),
>     signal: AbortSignal.timeout(15_000),
>   });
>   if (!response.ok) throw new Error(Request failed: ${response.status});
>   return response.json();
> }
>
> const project = 'payments-api';
> const content = 'The payments API requires an idempotency key for every charge request.';
> const saved = await request('remember', { content, type: 'fact', project });
> assert.equal(saved.success, true);
>
> const recalled = await request('search', {
>   query: 'idempotency key', project, targetLayer: 'memory', limit: 5,
> });
> assert(recalled.results.some(({ observation }) =>
>   observation.id === saved.memory.id && observation.narrative === content
> ), 'The saved memory was not returned');
>
> const record = await request(memories/${encodeURIComponent(saved.memory.id)});
> assert.equal(record.memory.content, content);
> console.log(Saved and recalled ${saved.memory.id});
> ```

Repeating the save can create a new version of a similar memory. Use the ID from the latest response when checking recall; superseded versions do not appear in normal search.

## Remove the example

To delete only the memory you created, set MEMORY_ID to its returned ID and run:

```bash theme={"dark"}
curl --fail-with-body -sS "$AGENTMEMORY_URL/agentmemory/forget" \
  -H "Authorization: Bearer $AGENTMEMORY_SECRET" \
  -H 'Content-Type: application/json' \
  -d "{\"memoryId\":\"$MEMORY_ID\"}"
```

Inspect the deletion response for success, notFound, or failed. See [Governance](by-subject/agentmemory-site/docs/agentmemory-site-docs-governance.md) for retention and deletion across a larger store.

## Use it in your application

Keep the same [project identifier](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-project-context.md) on saves and searches. Save useful facts after work completes, retrieve relevant context before the next task, and pass only the needed results to your agent. The API does not automatically insert them into your application's model prompt.

For context limits and progressive retrieval, see [Recall](by-subject/agentmemory-site/docs/agentmemory-site-docs-recall.md). For other endpoints and request rules, see the [REST API reference](by-subject/agentmemory-site/docs/agentmemory-site-docs-rest-api.md).
