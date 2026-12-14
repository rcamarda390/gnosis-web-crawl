---
title: "Create a relay: Authentication"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Create a relay: Authentication."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-configuration.md
  - by-subject/bifrost/relays/bifrost-relays-configuration-3.md
---

# Create a relay

> Source: https://docs.getbifrost.ai/relays/configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Create a relay: Authentication.

## Authentication

Callers never see or send the API's secret. They send their Bifrost virtual key, and Bifrost adds the relay's credential to each call before it goes out. Any credential header the caller sends (Authorization, x-api-key, api-key, cookies and similar) is removed first. Under query parameter auth, a caller's copy of the parameter is removed too, in any letter case (key, KEY, Key).

Pick the method the API expects under Authentication, either when you add the relay or on the Authentication tab of Edit Relay Config.

> [!NOTE]
>
> The caller's remaining headers then go through the global [header filter](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md) (client.header_filter_config). Headers matching its denylist are dropped. If its allowlist has entries, only matching headers are forwarded; if it is empty, every header the denylist does not match is forwarded. Content-Type, Content-Encoding, Accept, Accept-Language, User-Agent, Cache-Control, If-Match, If-None-Match, Range and X-Amz-Target bypass the filter, so neither list drops them. Route header matchers see only the forwarded headers, so a route that matches on a header the filter drops never matches.

| Method | auth.type | What Bifrost sends |
| - | - | - |
| Bearer token (default) | bearer | Authorization: Bearer <key> |
| Custom header | header | <Header Name>: <Value Prefix><key> |
| Query parameter | query | ?<Query Parameter>=<key> added to the URL |
| Basic auth | basic | Authorization: Basic ... |
| AWS SigV4 | aws_sigv4 | An AWS signature |
| No authentication | none | Nothing |

## Authentication (cont. 1)

> [tab] Bearer token
>
> The most common method. Enter the key under API Key, and Bifrost sends it as Authorization: Bearer <key>.
>
> The Authentication tab with Bearer token selected
>
> The same relay in config.json:
>
> ```json theme={null}
> {
>   "name": "web-search",
>   "base_url": "https://api.example.com",
>   "auth": { "type": "bearer" },
>   "credential": { "value": "env.WEB_SEARCH_API_KEY" }
> }
> ```

> [tab] Custom header
>
> For APIs that read the key from their own header, such as X-Api-Key. Enter the header under Header Name. Add a Value Prefix if the API wants text before the key, such as Token .
>
> The Authentication tab with Custom header selected and X-Api-Key as the header name
>
> A text-to-speech relay that sends its key in X-Api-Key, in config.json:
>
> ```json theme={null}
> {
>   "name": "text-to-speech",
>   "base_url": "https://speech.example.com",
>   "auth": { "type": "header", "header_name": "X-Api-Key" },
>   "credential": { "value": "env.TTS_API_KEY" }
> }
> ```
>
> If a caller sends their own copy of that header, it is removed.

> [tab] Query parameter
>
> For APIs that take the key in the URL, such as ?key=.... Enter the parameter name under Query Parameter.
>
> The Authentication tab with Query parameter selected and key as the parameter name
>
> A maps relay that sends its key as ?key=..., in config.json:
>
> ```json theme={null}
> {
>   "name": "maps",
>   "base_url": "https://maps.example.com/api",
>   "auth": { "type": "query", "query_param": "key" },
>   "credential": { "value": "env.MAPS_API_KEY" }
> }
> ```
>
> Bifrost removes any key parameter the caller sends and adds its own. The rest of the query string is forwarded as is. The key is also hidden in logs and in any redirect the API sends back.

## Authentication (cont. 2)

> [tab] Basic auth
>
> For APIs that use a username and password. Enter them under Credentials as username:password, and Bifrost encodes them.
>
> The Authentication tab with Basic auth selected and a username:password credential
>
> An internal API that uses basic auth, in config.json:
>
> ```json theme={null}
> {
>   "name": "internal-api",
>   "base_url": "https://internal.example.com",
>   "auth": { "type": "basic" },
>   "credential": { "value": "env.INTERNAL_API_CREDENTIALS" }
> }
> ```
