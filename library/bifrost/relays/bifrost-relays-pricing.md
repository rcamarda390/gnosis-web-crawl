---
title: "Pricing"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/pricing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Pricing."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-pricing-2.md
---

# Pricing

> Source: https://docs.getbifrost.ai/relays/pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Pricing.

> Price each relayed call with a fee per call, a price per unit read from the call, or the cost the API reports, and test it before callers see it.

Bifrost has no price list for the APIs you relay, so you tell it how each call is priced. The price is charged to the caller's budgets (virtual key, team, customer and, in Enterprise, business unit and project) and shown on the call's row in Relay Logs.

Only charged calls are priced: a [billable](by-subject/bifrost/relays/bifrost-relays-routes.md) route and a 2xx reply.

## How a call is priced

A call's cost is the sum of up to three parts:

1. Fee per call: a fixed amount for every charged call.
2. Units × price per unit: a quantity read from the call (credits, pages, characters, bytes) times what one unit costs.
3. Cost the API reports: some APIs return what the call cost them. Bifrost can add that amount.

```text theme={null}
cost = fee per call
     + billed units × price per unit
     + cost the API reports
```

You can use any combination. For example, a flat $0.001 per call plus $0.008 per credit the API says it used:

| API reply | Cost |
| - | - |
| {"usage": {"credits": 4}} | 0.001 + 4 × 0.008 = $0.033 |
| {"usage": {"credits": 1}} | 0.001 + 1 × 0.008 = $0.009 |

If a charged call has no units to read, it still costs the fee per call.

## Set the price

The relay's price applies to every route, unless a route sets its own.

> [tab] Web UI
>
> 1. Open Relays, select the relay and select Edit Relay Config.
> 2. On the General tab, under Pricing, fill in Fee per Call (USD), Price per Unit (USD) and where the units come from (see Where units come from).
> 3. Check the line under the fields, which spells out the price as you type, for example *Each counted call costs $0.001 / call + $0.008 / unit*.
> 4. Select Save General Configuration.
>
> The General tab's Pricing fields and price summary highlighted
>
> To set the price over the API, send the relay's usage with [Update relay](https://docs.getbifrost.ai/api-reference/relays/update-relay.md).

> [tab] config.json
>
> This charges $0.001 for every call, plus $0.008 for each credit the API reports at usage.credits in its reply:
>
> ```json theme={null}
> {
>   "relays": [
>     {
>       "name": "web-search",
>       "base_url": "https://api.example.com",
>       "auth": { "type": "bearer" },
>       "credential": { "value": "env.WEB_SEARCH_API_KEY" },
>       "usage": {
>         "cost_per_request": 0.001,
>         "units_path": "usage.credits",
>         "cost_per_unit": 0.008
>       },
>       "routes": [
>         { "method": "POST", "path": "/search" },
>         { "method": "POST", "path": "/extract" }
>       ]
>     }
>   ]
> }
> ```

> [tab] Helm
>
> The same price under bifrost.relays:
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
> ```
