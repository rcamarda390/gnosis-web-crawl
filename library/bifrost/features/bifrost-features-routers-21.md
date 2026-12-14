---
title: "Routers: Use suggestions through the API (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Use suggestions through the API (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-20.md
  - by-subject/bifrost/features/bifrost-features-routers-22.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Use suggestions through the API (cont. 1).

## Use suggestions through the API (cont. 1)

```bash theme={null}
R=http://localhost:8080/api/routing/model-routers/support

# 1. Start a run over the last 7 days, then poll until it is done
curl -X POST "$R/suggestions/runs?window=7d"
curl "$R/suggestions/runs" | jq '.runs[0] | {status, requests_read, created, refreshed, superseded, cost}'

# 2. Read the open suggestions
curl "$R/suggestions?status=open&limit=100" \
  | jq '.suggestions[] | {id, tier, phrases, category, request_count}'

# 3. Check what some phrases would do before adding them
curl -X POST "$R/suggestions/impact?window=7d" \
  -H "Content-Type: application/json" \
  -d '{
    "phrases": {
      "SIMPLE": ["please make a csv out of the following list:"],
      "MEDIUM": ["help me write a regex matching this pattern. explain it please."]
    }
  }' | jq '{changed_count, live_cost, draft_cost, savings, unpriced, tiers, attention}'

# 4. Add them, and mark the suggestions they came from as accepted
curl -X POST "$R/phrases" \
  -H "Content-Type: application/json" \
  -d '{
    "phrases": {
      "SIMPLE": ["please make a csv out of the following list:"],
      "MEDIUM": ["help me write a regex matching this pattern. explain it please."]
    },
    "suggestion_ids": ["<suggestion-id>", "<suggestion-id>"]
  }'
```

## Use suggestions through the API (cont. 2)

* Listing. status is a comma-separated list of open, accepted, dismissed, and superseded (default open). limit is 1 to 500 (default 100), with offset. The response also has total, counts per status, last_run, and next_run_at.
* Impact. phrases maps SIMPLE, MEDIUM, or COMPLEX to phrases added on top of the live ones; any text works, not only suggestions. An optional min_similarity (at least 0, below 1) tries a different cutoff for the draft. The response lists the first 25 changed requests, with their text when you can read their logs.
* Adding phrases. A phrase the tier already holds is skipped and reported. A phrase another tier holds, or a total past the 750-phrase limit, refuses the whole request and saves nothing. suggestion_ids is optional; each must be one of this router's open suggestions (404 if unknown, 409 if not open). The response lists what was added, skipped, and accepted.
* Status. An open suggestion can be accepted or dismissed, and either can be set back to open. Accepting this way only records the decision; its phrases are not served until you add them.

See the [Phrase Suggestions API reference](https://docs.getbifrost.ai/api-reference/routing/list-phrase-suggestions.md) for every field and response.

## Status and warmup

The decision model and the LLM classifier have no warmup: saved settings apply from the next request. A semantic router embeds its reference phrases in the background (warmup) after every change. Unchanged phrases are reused; changing the embedding provider or model re-embeds them all.

The dashboard and GET /api/routing/model-routers/{router_id}/status report:

| State | Meaning |
| - | - |
| disabled | No semantic embedding configuration. A decision-model or LLM router can still classify |
| warming | Reference phrases are being embedded (loaded / total tracks progress). If serving_previous is true, the previous generation keeps classifying |
| ready | The classifier is serving the current configuration |
| failed | The configuration failed to warm. When serving_previous is true, the previous generation keeps serving while you fix the problem. Retry with POST .../status/retry |

Every saved router keeps its classifier built while it is off, so status and testing work before you turn it on.
