---
title: "Routes"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/routes.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routes."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-routes-2.md
---

# Routes

> Source: https://docs.getbifrost.ai/relays/routes.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routes.

> Choose which operations of the API callers may use, which ones are charged, and which ones stream.

A route is one operation of the API that callers may use: a method and a path, such as POST /search. A relay only forwards calls that match one of its routes. Anything else is refused with 404, so callers can reach exactly what you listed and nothing more.

Each route also decides four things for the calls that match it:

* whether the call is charged (see Which calls are charged)
* whether the reply is streamed (see Streaming)
* whether it uses a different price from the rest of the relay (see [Pricing](by-subject/bifrost/relays/bifrost-relays-pricing.md))
* which fields are forced into the request body (see Force fields in the request body)

The route table of the web-search relay

## Add a route

> [tab] Web UI
>
> 1. Open Relays, select the relay, and select Add Route.
> 2. Pick the Method and enter the Path, such as /search.
> 3. Check Billable. It is on by default for POST and off for every other method.
> 4. Select Add Route.
>
> The Add route sheet with the method, path, header matchers, streaming, billable and pricing override fields
>
> The route table lists each route with its method, path, price and an Enabled switch. Use the ⋯ menu on a row to edit or delete the route.
>
> Routes are part of the relay, so over the API you send the whole relay with its routes list. See [Update relay](https://docs.getbifrost.ai/api-reference/relays/update-relay.md) in the API reference.

## Add a route (cont. 1)

> [tab] config.json
>
> This gives the web-search relay four routes: search, extract, read a result, and a delete route that is switched off:
>
> ```json theme={null}
> {
>   "relays": [
>     {
>       "name": "web-search",
>       "base_url": "https://api.example.com",
>       "auth": { "type": "bearer" },
>       "credential": { "value": "env.WEB_SEARCH_API_KEY" },
>       "routes": [
>         { "method": "POST", "path": "/search" },
>         { "method": "POST", "path": "/extract" },
>         { "method": "GET", "path": "/results/*" },
>         { "method": "DELETE", "path": "/results/*", "enabled": false }
>       ]
>     }
>   ]
> }
> ```
>
> | Field | Required | Description |
> | - | - | - |
> | method | Yes | GET, POST, PUT, PATCH, DELETE or HEAD. |
> | path | Yes | The path below the base URL. Can use wildcards; see Path patterns. |
> | headers | No | Headers the call must also carry. See Match on a header. |
> | enabled | No | false refuses matching calls. Default true. |
> | billable | No | Whether a successful call is charged. Default true for POST, false for the rest. |
> | stream | No | true always streams, false never streams. Leave it out for Auto. |
> | usage | No | A different price for this route. See [Pricing](by-subject/bifrost/relays/bifrost-relays-pricing.md). |
> | body_overrides | No | Fields forced into every request body. See Force fields in the request body. |
> | inherit_body_overrides | No | false leaves the relay's body_overrides out of this route. Default true. |

## Add a route (cont. 2)

> [tab] Helm
>
> The same four routes under bifrost.relays:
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
>       routes:
>         - method: POST
>           path: /search
>         - method: POST
>           path: /extract
>         - method: GET
>           path: "/results/*"
>         - method: DELETE
>           path: "/results/*"
>           enabled: false
> ```
