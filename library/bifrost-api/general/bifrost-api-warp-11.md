---
title: "Warp: GET /api/warp/log-index/status: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Warp: GET /api/warp/log-index/status: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-warp.md
  - by-subject/bifrost-api/general/bifrost-api-warp-10.md
  - by-subject/bifrost-api/general/bifrost-api-warp-12.md
---

# Warp

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Warp: GET /api/warp/log-index/status: responses (cont. 1).

## GET /api/warp/log-index/status: responses (cont. 1)

- state: string, required. unavailable: no vector store is connected. not_configured: no embedding model is set. indexing: a backfill is in flight. failed: the last backfill failed. ready: semantic search is usable.. One of: unavailable, not_configured, indexing, failed, ready
- vector_store_connected: boolean, required
- embedding_configured: boolean, required
- backfill: WarpBackfillStatus. The in-flight or latest backfill for the current namespace, when one exists.
  - id: string
  - status: string, required. One of: idle, pending, running, completed, failed, cancelled
  - start_time: string (date-time)
  - end_time: string (date-time)
  - total: integer (int64), required
  - scanned: integer (int64), required
  - indexed: integer (int64), required
  - skipped: integer (int64), required
  - failed: integer (int64), required
  - embedding_tokens: integer (int64). Tokens consumed by the job's embedding calls so far, across resumes of the same checkpoint.
  - embedding_cost: number (double). USD cost of the job's embedding calls so far, across resumes of the same checkpoint. Omitted when the deployment has no model catalog to price it.
  - last_error: string
  - message: string
  - created_at: string (date-time)
  - started_at: string (date-time)
  - completed_at: string (date-time)
- topics: object. How live topic filing is doing, when the index is usable and the log store keeps topics. The counts are deployment-wide, so a caller whose reads are narrowed gets no topics at all.
  - active_topics: integer, required
  - themes: integer, required
  - pooled: integer (int64), required. Requests waiting in the pool for a topic to be discovered.
  - requests_24h: integer (int64), required. Requests filed in the last 24 hours.
  - unmatched_24h: integer (int64), required. Of those, the requests that matched no topic.
  - unmatched_share_24h: number (double), required. unmatched_24h over requests_24h, or 0 when nothing was filed.

## GET /api/warp/log-index/status: responses (cont. 2)

- has_indexed_requests: boolean. Whether the configured namespace holds any indexed request to seed topics from. Reported only when topics is present and shows no active topics, so it is also absent when topic health is unavailable (for example to a caller with narrowed reads), not only when the vector store cannot say.

Response 403: Caller lacks WarpSession View (enterprise)

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## POST /api/warp/log-index/topics

Compute Warp topic clusters

Groups the indexed requests of a time window by meaning, names each
group with Warp's model, and stores the result for Warp's list_topics
tool.

This is the one-time seed for an embedding model. Once it has written
topics, they are kept up to date without another run: each newly indexed
request is filed under its topic, requests that match none are pooled
and clustered into new topics once topic_discovery_min_requests of
them are waiting, and an hourly pass retires topics that went quiet and
merges ones that came to mean the same thing. A second run for the same
model is refused with 409. Changing the embedding model starts over with
no topics, and so does upkeep retiring every topic. A run that finds no
indexed requests in the window completes without writing any, so the
model can still be seeded with another window.

One run reads every indexed request in the window. Up to 20,000 of
them, drawn from across the window, are clustered into topics, and the
rest are filed under their nearest topic as they are read (assigned
in the status).

Administrators only: the local admin in OSS, Warp Update in enterprise.

Operation ID: startWarpTopicClustering. Auth: ManagementBearerAuth.

## POST /api/warp/log-index/topics: request body

Required: yes.

Content type: application/json. Schema: WarpTopicsRequest

- start_time: string (date-time), required
- end_time: string (date-time), required
