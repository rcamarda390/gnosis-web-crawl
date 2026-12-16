---
title: "Routing: PUT /api/routing/model-routers/{router_id}: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: PUT /api/routing/model-routers/{router_id}: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-52.md
  - by-subject/bifrost-api/general/bifrost-api-routing-54.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: PUT /api/routing/model-routers/{router_id}: responses (cont. 5).

## PUT /api/routing/model-routers/{router_id}: responses (cont. 5)

  - enabled: boolean, required. Enable monotonic session tier retention; default is false.
- suggestions: object. Phrase suggestions for the semantic router. When enabled, a sample of the vectors the semantic classifier already computes is kept under each request's log ID (request text stays in the logs), and a run on the schedule clusters that traffic and asks the suggestion model for phrases. Vectors are captured only into the top-level vector_store, and not when that is Chromem, which keeps them in each gateway's memory; with no vector_store, or only the semantic classifier's embedded store, nothing is captured and no run has traffic to read. Captured vectors are deleted with their logs, and become due for deletion after lookback_days or the log retention, whichever is shorter; an hourly cleanup removes them, so one can remain up to an hour past that, and longer while the vector store is unavailable.
  - enabled: boolean, required. Capture a sample of classified requests and run suggestions on the schedule; default false. Runs started through the API need this block and a suggestion model (provider and model here, or an llm block), not enabled; a router left at false runs suggestions only on demand, each run first embedding the router's logged requests in its window that are not yet captured - the sample_rate share of those whose content was logged, up to max_clustered_requests per run and newest first, so a smaller backlog is embedded in full and older requests past the limit wait for later runs. A run started without a suggestion model is accepted and then fails. Estimates and impact replays need this block but not the suggestion model, which they do not call. Capture needs a top-level vector_store other than Chromem; without one, enabling captures nothing. Enabling requires the semantic classifier as the primary classifier (a semantic block, classifier not decision) and a suggestion model (provider and model here, or an llm block).

## PUT /api/routing/model-routers/{router_id}: responses (cont. 6)

  - sample_rate: number. Share of classified requests captured; default 0.1.
  - lookback_days: integer. Days of captured traffic a run draws on, and how long captured vectors are kept; default 7.
  - schedule: object. When suggestion runs start - at start_at and every fixed interval after it, the same on every node. Default daily at 03:00 UTC.
    - every: string. The interval, as a fixed duration - hours (1h-23h), days (1d-30d) or weeks (1w-4w). Default 1d.
    - start_at: string (date-time). The first run, an RFC 3339 time such as 2026-11-12T03:00:00Z. Runs repeat every interval from it, so it also sets the time of day (in UTC - a daily run moves by an hour of local time across a daylight-saving change). Default 1970-01-01T03:00:00Z.
  - max_clustered_requests: integer. Most captured requests one run clusters; the rest of the window is counted into the clusters found. Default 20000.
  - min_cluster_requests: integer. Smallest cluster, in requests, a suggestion is written for; default 6. A run raises it to 0.1% of the requests in its window when that is larger.
  - provider: string. Provider of the suggestion model. Set together with model; both omitted use the llm block's model.
  - model: string. Suggestion model. Set together with provider; both omitted use the llm block's model.
  - instructions: string. Replaces the shipped suggestion instructions (served as suggestion_default_instructions by the status endpoint). Tier definitions and the fixed output and safety rules are added either way.
  - tier: object. How each suggestion's tier is decided, after its phrases are written. Omitted: the llm classifier on the phrase model.
    - classifier: string. llm: a chat model prompted with instructions, the tier definitions, and the router's own phrases as examples. decision: a decision model asked one choice question with the router's tier definitions and its own phrases as examples. Shipped default phrases are never used as examples.. One of: llm, decision
