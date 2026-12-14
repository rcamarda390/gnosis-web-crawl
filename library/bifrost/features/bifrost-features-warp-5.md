---
title: "Warp: Backfill"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/warp.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Warp: Backfill."
relates_to:
  - by-subject/bifrost/features/bifrost-features-warp.md
  - by-subject/bifrost/features/bifrost-features-warp-4.md
  - by-subject/bifrost/features/bifrost-features-warp-6.md
---

# Warp

> Source: https://docs.getbifrost.ai/features/warp.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Warp: Backfill.

## Backfill

Logs written before Warp was configured, or dropped during a burst, are added with a backfill.

> [tab] Web UI
>
> Warp backfill embeddings section
>
> 1. Go to Settings > Warp > Backfill embeddings.
> 2. Choose a date range. The default is the last 7 days.
> 3. Click Start backfill.
>
> Save any configuration changes first: the button is disabled while the page has unsaved changes. Progress shows in the section, with indexed, skipped, and failed counts and the embedding spend so far. It also appears as Indexing logs for Warp under [Background jobs](by-subject/bifrost/features/bifrost-features-observability-default.md).
>
> A cancelled or interrupted backfill can be continued with Resume backfill, or discarded with Start fresh instead.

> [tab] API
>
> Start a backfill over a time range:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/warp/log-index/backfill \
>   -H "Content-Type: application/json" \
>   -d '{
>     "start_time": "2026-10-01T00:00:00Z",
>     "end_time": "2026-10-08T00:00:00Z"
>   }'
> ```
>
> Set "restart": true to discard a saved checkpoint and start over.
>
> Check progress, or cancel:
>
> ```bash theme={null}
> curl http://localhost:8080/api/warp/log-index/backfill/status
> curl -X POST http://localhost:8080/api/warp/log-index/backfill/cancel
> ```
>
> GET /api/warp/log-index/status reports the index as a whole: whether the vector store is connected, whether embedding is configured, and the latest backfill.

Only one backfill runs at a time. Starting a second one returns 409 with the running job's status. A backfill stops on its own after 100 consecutive embedding failures.

## Change the embedding model

Vectors from different embedding models cannot be compared. When you change the embedding provider, model, or dimension, you must also choose a new Log embedding namespace. Bifrost rejects the save otherwise. The new namespace starts empty, so run a backfill to fill it.

You cannot change the embedding configuration while a backfill is running. Cancel it first.

## Use Warp

Warp chat panel

Open Warp from Ask Warp in the top bar, or press <kbd>⌘</kbd> <kbd>I</kbd> (<kbd>Ctrl</kbd> <kbd>I</kbd> on Windows and Linux). On wide screens it opens as a resizable panel docked on the right. On narrow screens it opens full width.

Some questions to start with:

* "What did I spend on each provider in the last 7 days?"
* "Which model had the worst p99 latency yesterday?"
* "Who are my top 5 users by cost this week?"
* "Show me failed requests in the last 24 hours"

While Warp works, the panel shows each tool it calls and how long the call took. You can type follow-up questions while an answer is still streaming. They are sent in order.

In the panel:

* Model switcher - Under the input, choose any model an administrator exposed in Models. The default is marked Default. Your choice is remembered in the browser.
* Clarifying questions - When Warp needs to know something, such as which team or time window you mean, it shows a Question card with options. Pick one with the mouse or the arrow keys, or type your own answer when the card allows it. Skip tells Warp to use its best judgement and say what it assumed.
* Charts - Answers can include line or bar charts of requests, errors, error rate, cost, tokens, or latency. Each chart has an Open in Logs link to the underlying rows.
* Log links - Links in an answer open the Logs page with the matching filters applied. Warp only shows links built from queries it actually ran.
* New chat - Click New chat in the header, or type /clear.
* Chat history - Click Chat history to reopen or delete earlier conversations. Each one lists its token usage and cost.

If Warp is off or not configured, the panel says so and links to the settings page.

> [!NOTE]
>
> When Warp runs out of iterations before it finishes researching, it still answers with what it found and marks the answer as partial. Raise Max iterations if this happens often.
