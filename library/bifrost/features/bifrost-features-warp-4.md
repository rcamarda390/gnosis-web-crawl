---
title: "Warp: Settings reference (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/warp.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Warp: Settings reference (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-warp.md
  - by-subject/bifrost/features/bifrost-features-warp-3.md
  - by-subject/bifrost/features/bifrost-features-warp-5.md
---

# Warp

> Source: https://docs.getbifrost.ai/features/warp.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Warp: Settings reference (cont. 1).

## Settings reference (cont. 1)

| Field | UI label | Default | Rules | Description |
| - | - | - | - | - |
| reasoning_effort | Reasoning effort | Provider default | none, minimal, low, medium, high, xhigh, max | Effort level for reasoning models. Leave it unset for models that are not reasoning models. |
| embedding_provider, embedding_model | Embedding provider / model | - | Required when enabled | The model used to index and search logs. |
| embedding_api_key_id | Embedding API key | Any key | - | Pins embedding calls to one key. |
| embedding_dimension | Embedding dimension | 1536 | Required when enabled | The vector size the embedding model returns. |
| log_vector_store_namespace | Log embedding namespace | BifrostWarpLogs | Must change when the embedding provider, model, or dimension changes | The vector store namespace holding Warp's log index. |
| semantic_search_threshold | Similarity threshold | 0.5 | Greater than 0, at most 1 | Minimum similarity for a semantic search match. |
| semantic_search_limit | Maximum matches | 10 | 1–25 | Most matches one semantic search returns. |
| topic_discovery_min_requests | New topic threshold | 100 | 10–20000 | How many requests that matched no topic must be waiting before Warp clusters them into new topics. |

## Index logs for semantic search

Semantic search works over an embedding index of your logs, stored in the vector store under log_vector_store_namespace.

## What gets indexed

A log is indexed when all of these are true:

* It is a chat completion or Responses API request, streaming or not.
* It has finished: its status is success, error, or cancelled.
* Its content is logged. Logs with [content logging](by-subject/bifrost/features/bifrost-features-observability-content-logging.md) turned off are skipped.
* It is not Warp's own traffic.

For each log, Warp embeds the user input and the assistant output, up to 16 KB of text. Alongside the vector it stores filterable metadata: provider, model, status, latency, cost, token counts, app, virtual key, user, team, customer, and business unit.

## Live indexing

Once Warp is configured, each new log is embedded in the background as it is written, two at a time from a queue of 256. If logs arrive faster than they can be embedded, the queue fills and further logs are dropped from the index, each with a warp log embedding queue is full; skipped log <id> warning in the server log. They stay in the logs store, and a backfill can add them to the index later. Live indexing keeps up only while the embedding call is fast enough for your log volume, so if the warning repeats under steady traffic, check the embedding provider's latency and schedule backfills over the gaps.
