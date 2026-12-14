---
title: "Routes: Path patterns"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/routes.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routes: Path patterns."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-routes.md
  - by-subject/bifrost/relays/bifrost-relays-routes-3.md
---

# Routes

> Source: https://docs.getbifrost.ai/relays/routes.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routes: Path patterns.

## Path patterns

A path is compared one segment (the part between two /) at a time.

| Pattern | Matches | Does not match |
| - | - | - |
| /search | /search | /search/, /v1/search |
| /results/* | /results/abc, /results/123 | /results, /results/abc/pages |
| /v1/*/predict | /v1/vision/predict | /v1/a/b/predict |
| `/v1/**` | /v1, /v1/x, /v1/x/y/z | /v2/x |
| `/jobs/**/status` | /jobs/1/status, /jobs/a/b/status | /jobs/status, /jobs/metrics |
| / | / only | anything else |

* * matches anything inside one segment. ? and [abc] work as they do in a shell.
* A trailing `**` matches everything below a path, including the path itself.
* A `**` in the middle matches one or more segments, up to 80, and never an empty, . or .. segment, even with ;params after it. A trailing `**` also refuses . and .. segments. A path can have only one `**`.
* The path is matched after URL decoding, so /files/a%2Fb is treated as /files/a/b.

## Route order

A request can match several routes, and Bifrost uses the most specific one, whatever order the routes are listed in:

1. Exact paths, such as /results/latest.
2. Paths with *, ? or [abc], such as /results/*.
3. Paths with `**` in the middle, such as `/jobs/**/status`.
4. Paths ending in `/**`, deepest first, so `/**` is tried last.

On the same method and path, a route goes first when it is provably narrower than another, and an exact header value goes before a wildcard that can also match it, so a route with no header matchers comes last. Routes that neither rule separates keep the order they were first added in, which is the order the relay lists them in. Moving an existing route up or down the list when you save does not change it; delete the route and add it again to move it to the end. A route moved ahead of a broader one can also pass a route listed between them. For example, with routes listed as B, X and A, where A is narrower than B, A can end up ahead of X too. To keep X ahead of A, X has to be listed above B. A disabled route still takes the requests it matches and answers 404, so a disabled `/**` only blocks paths that no narrower route matches.

## Match on a header

Some APIs send every operation to the same path and name the operation in a header instead. AWS APIs do this: every Amazon Translate call is POST /, and the X-Amz-Target header says whether it is TranslateText or ListLanguages. To tell those apart, a route can also require headers.

> [tab] Web UI
>
> 1. Open the route, or select Add Route.
> 2. Under Header Matchers, enter the header Name (X-Amz-Target) and the Value it must have (AWSShineFrontendService_20170701.TranslateText). Add more rows if the call must carry more than one header.
> 3. Select Save Route.
>
> The route sheet with Header Matchers highlighted, matching X-Amz-Target

> [tab] config.json
>
> This translate relay has two routes on the same path. Translating text is charged; listing languages is free:
>
> ```json theme={null}
> {
>   "relays": [
>     {
>       "name": "translate",
>       "base_url": "https://translate.us-east-1.amazonaws.com",
>       "auth": { "type": "aws_sigv4", "aws": { "service": "translate" } },
>       "credential": { "aws": { "region": "us-east-1" } },
>       "routes": [
>         {
>           "method": "POST",
>           "path": "/",
>           "headers": { "X-Amz-Target": "AWSShineFrontendService_20170701.TranslateText" }
>         },
>         {
>           "method": "POST",
>           "path": "/",
>           "headers": { "X-Amz-Target": "AWSShineFrontendService_20170701.List*" },
>           "billable": false
>         }
>       ]
>     }
>   ]
> }
> ```
