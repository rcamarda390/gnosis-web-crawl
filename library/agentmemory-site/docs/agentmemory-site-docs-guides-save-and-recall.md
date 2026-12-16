---
title: "Save and recall with the API"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/guides/save-and-recall.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Save and recall with the API."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-save-and-recall-2.md
---

# Save and recall with the API

> Source: https://www.agent-memory.dev/docs/guides/save-and-recall.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Save and recall with the API.

> Store a decision, search for it, and read the complete memory using curl or JavaScript.
This walkthrough uses the local REST API and keyword search. It needs Node.js 20 or newer, a running AgentMemory instance, and no model key. Start the daemon with npx -y @agentmemory/agentmemory@latest if you have not completed the [quickstart](by-subject/agentmemory-site/docs/agentmemory-site-docs-quickstart.md).

## Connect to your local instance

The examples below use the default loopback address. They read the generated secret only if you have not already exported AGENTMEMORY\_SECRET. If you configured a custom secret in .env, export that same value in this terminal first. Do not print or commit it.
```bash theme={"dark"}
export AGENTMEMORY\_URL=http://127.0.0.1:3111
if [ -z "${AGENTMEMORY\_SECRET:-}" ]; then
export AGENTMEMORY\_SECRET="$(cat "$HOME/.agentmemory/secret")"
fi
```
For a different data directory, instance, or remote server, use its URL and matching credential instead. Local credential discovery does not apply to remote servers. See [Authentication](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md).

## Save and find a decision

> [tab] curl
>
> Save a fact with a project identifier:
>
> ```bash theme={"dark"}
> curl --fail-with-body -sS "$AGENTMEMORY\_URL/agentmemory/remember" \
> -H "Authorization: Bearer $AGENTMEMORY\_SECRET" \
> -H 'Content-Type: application/json' \
> -d '{"content":"The payments API requires an idempotency key for every charge request.","type":"fact","project":"payments-api"}'
> ```
>
> Expect HTTP 201, success: true, and a memory object containing id, content, and project. Keep the returned memory.id for the next step.
>
> Search with the same project and restrict results to durable memories:
>
> ```bash theme={"dark"}
> curl --fail-with-body -sS "$AGENTMEMORY\_URL/agentmemory/search" \
> -H "Authorization: Bearer $AGENTMEMORY\_SECRET" \
> -H 'Content-Type: application/json' \
> -d '{"query":"idempotency key","project":"payments-api","targetLayer":"memory","limit":5}'
> ```
>
> Find the saved ID in results[].observation.id and the sentence in results[].observation.narrative. The search response uses the observation field for both memories and session observations. HTTP 200 alone does not prove recall succeeded.
>
> Read the complete record, replacing the example ID with the value returned by the save:
>
> ```bash theme={"dark"}
> MEMORY\_ID=mem\_replace\_with\_saved\_id
> curl --fail-with-body -sS "$AGENTMEMORY\_URL/agentmemory/memories/$MEMORY\_ID" \
> -H "Authorization: Bearer $AGENTMEMORY\_SECRET"
> ```
> [tab] JavaScript
>
> Save this as memory-example.mjs and run node memory-example.mjs in the terminal where you set the environment variables. It uses Node's built-in fetch.
>
> ```javascript theme={"dark"}
> import assert from 'node:assert/strict';
>
> const base = process.env.AGENTMEMORY\_URL;
> const secret = process.env.AGENTMEMORY\_SECRET;
> assert(base && secret, 'Set AGENTMEMORY\_URL and AGENTMEMORY\_SECRET');
>
> async function request(path, body) {
> const response = await fetch(${base}/agentmemory/${path}, {
> method: body ? 'POST' : 'GET',
