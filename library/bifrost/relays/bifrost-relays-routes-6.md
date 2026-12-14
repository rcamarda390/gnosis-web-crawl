---
title: "Routes: Relay any path"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/routes.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routes: Relay any path."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-routes.md
  - by-subject/bifrost/relays/bifrost-relays-routes-5.md
  - by-subject/bifrost/relays/bifrost-relays-routes-7.md
---

# Routes

> Source: https://docs.getbifrost.ai/relays/routes.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routes: Relay any path.

## Relay any path

Relay Any Path on the General tab (skip_route_check: true) forwards calls that match no route instead of refusing them. Those calls use the relay's default price and only the relay's forced body fields, and only POST calls are charged. Disabled routes still refuse their calls.

The General tab with the Relay Any Path switch highlighted

> [!WARNING]
>
> With Relay Any Path on, callers can reach every endpoint of the API using the relay's credential. Prefer listing routes. Use this only for an API you fully trust, or while you are still finding out which endpoints you need.

## Streaming

A relay sends back a reply in one of two ways:

* Normal: Bifrost waits for the whole reply, prices it, then returns it. This is how most calls work.
* Streamed: Bifrost passes the reply to the caller piece by piece as it arrives, and prices it when it ends. Use this for server-sent events, live search results or audio.

The caller cannot choose. Sending Accept: text/event-stream or "stream": true changes nothing on its own. The relay decides, in this order:

1. The route's Streaming setting: Always stream (stream: true) or Never stream (stream: false).
2. Always-Stream Paths on the Advanced tab (streaming.paths): calls whose path matches one of these patterns always stream.
3. Otherwise (Auto), the API's reply decides. A reply with Content-Type: text/event-stream is streamed, and anything else is handled normally.

> [tab] Web UI
>
> * For one route: open the route and set Streaming to Always stream or Never stream.
> * For a group of paths: open Edit Relay Config → Advanced and add one pattern per line under Always-Stream Paths, such as /v1/speech/*/stream.
> * How long a stream may stay quiet: set Stream Idle Timeout on the [Network](by-subject/bifrost/relays/bifrost-relays-configuration.md) tab.
>
> The Advanced tab with Always-Stream Paths highlighted

## Streaming (cont. 1)

> [tab] config.json
>
> This text-to-speech relay returns ordinary audio on /v1/speech/<voice> and streams audio on /v1/speech/<voice>/stream. The streaming.paths pattern makes every .../stream call stream, and the idle timeout lets a stream pause for up to 2 minutes:
>
> ```json theme={null}
> {
>   "relays": [
>     {
>       "name": "text-to-speech",
>       "base_url": "https://speech.example.com",
>       "auth": { "type": "header", "header_name": "X-Api-Key" },
>       "credential": { "value": "env.TTS_API_KEY" },
>       "streaming": { "paths": ["/v1/speech/*/stream"] },
>       "network": { "stream_idle_timeout_in_seconds": 120 },
>       "routes": [
>         { "method": "POST", "path": "/v1/speech/*" },
>         { "method": "POST", "path": "/v1/speech/*/stream" }
>       ]
>     }
>   ]
> }
> ```
>
> To force one route instead, set "stream": true (or false) on that route.

> [tab] Helm
>
> The same relay under bifrost.relays:
>
> ```yaml theme={null}
> bifrost:
>   relays:
>     - name: text-to-speech
>       base_url: "https://speech.example.com"
>       auth:
>         type: header
>         header_name: X-Api-Key
>       credential:
>         value: "env.TTS_API_KEY"
>       streaming:
>         paths:
>           - "/v1/speech/*/stream"
>       network:
>         stream_idle_timeout_in_seconds: 120
>       routes:
>         - method: POST
>           path: "/v1/speech/*"
>         - method: POST
>           path: "/v1/speech/*/stream"
> ```

What the caller receives:

* The API's status, headers and bytes, unchanged. Bifrost adds Cache-Control: no-cache and X-Accel-Buffering: no so proxies in between do not hold the stream back.
* The API has Timeout seconds to start replying. After that, the stream is closed only if it goes quiet for longer than Stream Idle Timeout (both on the [Network](by-subject/bifrost/relays/bifrost-relays-configuration.md) tab).

## Streaming (cont. 2)

A stream is charged when it ends, including when the caller disconnects early: what was already sent is still charged, and the log row is marked cancelled. See [Streamed replies](by-subject/bifrost/relays/bifrost-relays-pricing.md) for how a stream is priced.
