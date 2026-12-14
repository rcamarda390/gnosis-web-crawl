---
title: "Routes: Force fields in the request body (cont. 1)"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/routes.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routes: Force fields in the request body (cont. 1)."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-routes.md
  - by-subject/bifrost/relays/bifrost-relays-routes-3.md
  - by-subject/bifrost/relays/bifrost-relays-routes-5.md
---

# Routes

> Source: https://docs.getbifrost.ai/relays/routes.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routes: Force fields in the request body (cont. 1).

## Force fields in the request body (cont. 1)

> [tab] config.json
>
> This web-search relay asks for usage on every call, and its search route always runs an advanced search:
>
> ```json theme={null}
> {
>   "relays": [
>     {
>       "name": "web-search",
>       "base_url": "https://api.tavily.com",
>       "auth": { "type": "bearer" },
>       "credential": { "value": "env.TAVILY_API_KEY" },
>       "usage": { "units_path": "usage.credits", "cost_per_unit": 0.008 },
>       "body_overrides": { "include_usage": true },
>       "routes": [
>         { "method": "POST", "path": "/search", "body_overrides": { "search_depth": "advanced" } },
>         { "method": "POST", "path": "/extract" }
>       ]
>     }
>   ]
> }
> ```

> [tab] Helm
>
> The same relay under bifrost.relays:
>
> ```yaml theme={null}
> bifrost:
>   relays:
>     - name: web-search
>       base_url: "https://api.tavily.com"
>       auth:
>         type: bearer
>       credential:
>         value: "env.TAVILY_API_KEY"
>       usage:
>         units_path: usage.credits
>         cost_per_unit: 0.008
>       body_overrides:
>         include_usage: true
>       routes:
>         - method: POST
>           path: /search
>           body_overrides:
>             search_depth: advanced
>         - method: POST
>           path: /extract
> ```

Each key is a path of object keys joined by dots. options.depth sets depth inside options, and creates options if the call has none. A key is ASCII letters, digits, _ or -, and cannot be only digits or -1, so a path never points into a list. Two paths that reach one parent must spell it the same way: options.depth with Options.mode is refused when the relay is saved.

What the API receives, with include_usage: true set:

## Force fields in the request body (cont. 2)

| The caller sends | The API receives |
| - | - |
| {"query": "x"} | {"query": "x", "include_usage": true} |
| {"query": "x", "include_usage": false} | {"query": "x", "include_usage": true} |
| {"query": "x", "include_usage": true} | The body unchanged |
| No body on POST, PUT or PATCH | {"include_usage": true}, sent as application/json unless the call already names a JSON content type (such as application/x-amz-json-1.1), which is kept |
| No body on GET, HEAD or DELETE | No body |

A call is refused with 400, before it reaches the API, when Bifrost cannot guarantee the fields:

* The body is not a JSON object: form data, plain text, or a JSON list. Spaces, tabs and line breaks alone count as no body; any other character, such as a non-breaking space, makes it a body that is not JSON.
* The body is sent with a content type that is not JSON, such as application/x-www-form-urlencoded, even when its text parses as JSON. A body with no content type is read as JSON. application/json, a +json or -json type such as application/vnd.api+json, and application/x-amz-json-1.1 are accepted. Other types are refused, even ones that contain json, such as application/jsonp.
* The body nests objects or arrays more than 1000 levels deep.
* The body names a forced field twice, such as "include_usage" written two times, or under different letter case, such as "Include_Usage". Many APIs read the last copy or ignore case, so the caller's value could win.
* The body holds something other than an object where the path continues, such as "options": 5 for options.depth.

Compressed bodies (Content-Encoding: gzip, br, deflate or zstd) work: Bifrost decompresses every request before it reaches a relay. The fields are set before anything else reads the body, so the [price](by-subject/bifrost/relays/bifrost-relays-pricing.md), the Relay Logs row and the API all see the body that was sent.
