---
title: "Routes: Match on a header (cont. 1)"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/routes.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routes: Match on a header (cont. 1)."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-routes.md
  - by-subject/bifrost/relays/bifrost-relays-routes-2.md
  - by-subject/bifrost/relays/bifrost-relays-routes-4.md
---

# Routes

> Source: https://docs.getbifrost.ai/relays/routes.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routes: Match on a header (cont. 1).

## Match on a header (cont. 1)

> [tab] Helm
>
> The same two routes under bifrost.relays:
>
> ```yaml theme={null}
> bifrost:
>   relays:
>     - name: translate
>       base_url: "https://translate.us-east-1.amazonaws.com"
>       auth:
>         type: aws_sigv4
>         aws:
>           service: translate
>       credential:
>         aws:
>           region: us-east-1
>       routes:
>         - method: POST
>           path: /
>           headers:
>             X-Amz-Target: "AWSShineFrontendService_20170701.TranslateText"
>         - method: POST
>           path: /
>           headers:
>             X-Amz-Target: "AWSShineFrontendService_20170701.List*"
>           billable: false
> ```

How header matching works:

* Header names ignore case. Values are case-sensitive and can use * and ?, as in ...List* above.
* The call must carry every listed header. A route without header matchers matches on method and path alone.
* If the relay sets the same header under [Extra headers](by-subject/bifrost/relays/bifrost-relays-configuration.md), the route sees the relay's value, since that is what reaches the API.
* A call that sends the same header twice with different capitalization (X-Amz-Target and x-amz-target) is refused with 400.

Some headers a caller sends are removed before the route check, so a route can never match on them: method overrides (X-HTTP-Method-Override, X-HTTP-Method, X-Method-Override, so a caller cannot run a call as another method than the one it was routed and priced as; one you set yourself, in the relay's extra headers or a [job status check](by-subject/bifrost/relays/bifrost-relays-async-jobs.md), is sent as configured), credential headers (Authorization, x-api-key and similar), Bifrost's own x-bf-* headers, Host, Content-Length and connection headers.

## Force fields in the request body

Some APIs only report usage, or only behave the way you want, when the request asks for it. Tavily, for example, puts the credits a call used in its reply only when the request carries "include_usage": true. If callers can leave that out, the relay has no credits to [price](by-subject/bifrost/relays/bifrost-relays-pricing.md). Body overrides set such fields on every call, whatever the caller sent.

You can set them on the relay, for every call, and on a route, for the calls that match it. On a route, a field with the same path as one on the relay replaces the relay's value. With Relay Any Path on, a call that matches no route gets only the relay's fields, so a field every call needs belongs on the relay.

> [tab] Web UI
>
> For every call through the relay:
>
> 1. Open the relay, select Edit Relay Config, and open the Advanced tab.
> 2. Under Enforced Body Fields, enter the Name (include_usage) and the Value (true).
> 3. Select Save Advanced Configuration.
>
> The Advanced tab with Enforced Body Fields setting include\_usage to true
>
> For one route:
>
> 1. Open the route, or select Add Route.
> 2. Under Enforced Body Fields, enter each field. Fields the relay already enforces are listed below the table.
> 3. Select Save Route. The route table marks the route with the number of fields it enforces, such as 2 enforced fields.
>
> The route sheet with Enforced Body Fields setting search\_depth to advanced, and include\_usage listed as enforced by the relay
>
> The value is JSON: true, 5, null, {"max": 3}, or text in quotes such as "advanced". A bare word like advanced is refused.
