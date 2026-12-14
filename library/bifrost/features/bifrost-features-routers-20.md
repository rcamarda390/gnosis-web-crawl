---
title: "Routers: Estimating impact"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Estimating impact."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-19.md
  - by-subject/bifrost/features/bifrost-features-routers-21.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Estimating impact.

## Estimating impact

The impact replay routes the router's sampled requests from the window twice, by nearest phrase: once with the live phrases, and once with the draft phrases added. It reports how many requests each tier gets under both, the requests that change tier, and the estimated savings. Nothing is saved.

Impact replay of the last 7 days over 5,002 captured requests: 2,487 requests (49.7%) would change tier with estimated savings of \$2.00, a tier mix table of live and draft counts for Simple, Medium, Complex and No match, and a draft bar with 73 groups not live yet

How the savings are priced:

* Only requests that change tier are priced, both sides at the router's current models.
* The live side is the request's logged tokens at the highest-weighted model of its live tier. When the live tier has no model, or the request had no match, it is the model that actually served the request.
* The draft side is the same tokens at the highest-weighted model of its new tier.
* Prices are list prices from the model catalog, before caching. A different model's answer is assumed to be the same length.
* A request that moves into no match, to a tier without a model or a known price, or whose log is gone, is counted as unpriced.
* Past 10,000 requests, a uniform sample of the window is replayed and its costs are scaled up to the whole window.

The replay matches each request on its own, without session-aware routing or the fallback classifier, so live results differ slightly.

Needs your attention lists draft phrases that take requests the live phrases matched confidently in another tier: at least 0.60 similarity, or 0.20 above min_similarity when that is higher. Review those groups before you apply.

## Use suggestions through the API

Every endpoint is under /api/routing/model-routers/{router_id}. They work whether or not the feature flag is on, and on a router with enabled: false, as long as it has a suggestions block.

| Method and path | What it does |
| - | - |
| GET .../suggestions/runs/estimate?window=7d | Size a run before starting it |
| POST .../suggestions/runs?window=7d | Start a run now. Returns 202 with the run_id |
| GET .../suggestions/runs | List runs, newest first, with their counts, cost, and status |
| POST .../suggestions/runs/{run_id}/cancel | Cancel a queued or running run. What it found so far is kept |
| GET .../suggestions?status=open | List suggestions, largest group first |
| GET .../suggestions/{suggestion_id} | One suggestion, with the text of its example requests |
| PUT .../suggestions/{suggestion_id}/status | Accept, dismiss, or reopen a suggestion without changing phrases |
| POST .../suggestions/test | Route example requests against the live phrases and the phrases given |
| POST .../suggestions/impact?window=7d | Replay the window with extra phrases and price the change |
| POST .../phrases | Add phrases to the router and serve them. The only call that changes routing |

window takes hours or days, such as 24h or 7d, up to lookback_days. Leave it out to read the whole lookback.
