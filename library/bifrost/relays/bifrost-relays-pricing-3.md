---
title: "Pricing: Price one route differently"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/pricing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Pricing: Price one route differently."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-pricing.md
  - by-subject/bifrost/relays/bifrost-relays-pricing-2.md
  - by-subject/bifrost/relays/bifrost-relays-pricing-4.md
---

# Pricing

> Source: https://docs.getbifrost.ai/relays/pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Pricing: Price one route differently.

## Price one route differently

A route can have its own price. Any field the route leaves empty uses the relay's value. Set a numeric field (fee, price per unit, minimum units) to 0 to drop it on that route. Reported Cost Path is a path, not a number, so a route cannot waive it this way: an empty route path always inherits the relay's path. To stop charging reported cost on only some routes, set cost_path per route instead of on the relay, and leave it out of the routes you don't want it on.

> [tab] Web UI
>
> 1. Open the route from the ⋯ menu in the route table.
> 2. Expand Pricing Override. The relay's values are shown in grey as hints.
> 3. Fill in only the fields that differ for this route, such as Price per Unit (USD).
> 4. Select Save Route.
>
> The route sheet's Pricing Override section highlighted, with Price per Unit set to 0.016
>
> The route table shows each route's price, with an override badge on routes that change it.

> [tab] config.json
>
> Here /search uses the relay's price, /extract charges double per credit, and /map is free:
>
> ```json theme={null}
> {
>   "relays": [
>     {
>       "name": "web-search",
>       "base_url": "https://api.example.com",
>       "auth": { "type": "bearer" },
>       "credential": { "value": "env.WEB_SEARCH_API_KEY" },
>       "usage": { "cost_per_request": 0.001, "units_path": "usage.credits", "cost_per_unit": 0.008 },
>       "routes": [
>         { "method": "POST", "path": "/search" },
>         { "method": "POST", "path": "/extract", "usage": { "cost_per_unit": 0.016 } },
>         { "method": "POST", "path": "/map", "usage": { "cost_per_request": 0, "cost_per_unit": 0 } }
>       ]
>     }
>   ]
> }
> ```

## Price one route differently (cont. 1)

> [tab] Helm
>
> The same routes under bifrost.relays:
>
> ```yaml theme={null}
> bifrost:
>   relays:
>     - name: web-search
>       base_url: "https://api.example.com"
>       auth:
>         type: bearer
>       credential:
>         value: "env.WEB_SEARCH_API_KEY"
>       usage:
>         cost_per_request: 0.001
>         units_path: "usage.credits"
>         cost_per_unit: 0.008
>       routes:
>         - method: POST
>           path: /search
>         - method: POST
>           path: /extract
>           usage:
>             cost_per_unit: 0.016
>         - method: POST
>           path: /map
>           usage:
>             cost_per_request: 0
>             cost_per_unit: 0
> ```

| Route | Price |
| - | - |
| POST /search | $0.001 + credits × $0.008: everything comes from the relay |
| POST /extract | $0.001 + credits × $0.016: only the unit price is changed |
| POST /map | $0: still counted as a request, but free |

## Streamed replies

A [streamed](by-subject/bifrost/relays/bifrost-relays-routes.md) call is priced when the stream ends:

* Server-sent events: Bifrost reads the events that carry a mapped field (units, reported cost, tokens) as they pass. For each field it keeps the last value reported, which is how most APIs report running totals.
* Priced by size (body_bytes or body_chars from the response): body_bytes counts the bytes forwarded; body_chars counts their characters, read as they arrive. Either way, a streamed audio reply is charged the same as a normal one.
* Units from the request: known before the stream starts, so they work exactly as for normal calls.
* Other streams (not events, not priced by size) are passed through without being read, so only the fee per call and any request-side units apply.

If the caller disconnects early, what was already sent is still charged.
