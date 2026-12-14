---
title: "Troubleshooting: The call times out"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/troubleshooting.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Troubleshooting: The call times out."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-troubleshooting.md
  - by-subject/bifrost/relays/bifrost-relays-troubleshooting-2.md
  - by-subject/bifrost/relays/bifrost-relays-troubleshooting-4.md
---

# Troubleshooting

> Source: https://docs.getbifrost.ai/relays/troubleshooting.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Troubleshooting: The call times out.

## The call times out

Why: a normal call took longer than Timeout (seconds) (60 by default). A stream is bound by the same Timeout (seconds) while it waits for the API to start replying, and by Stream Idle Timeout (seconds) (60 by default) once it has started, if it then goes quiet.

The error names the setting that fired and its value. If it says *connecting to the upstream timed out after N seconds*, a fixed connection limit fired (such as the 10-second TLS handshake), which no relay setting raises: check the network path to the API and its TLS instead.

Fix: raise the relevant value on the relay's [Network](by-subject/bifrost/relays/bifrost-relays-configuration.md) tab — Timeout (seconds) for a slow-to-start reply, Stream Idle Timeout (seconds) for a stream that stalls partway through.

## The cost is 0 or wrong

Open the call in Relay Logs and look at the Cost block: it shows the fee per call, the price per unit, the units read and the units billed. Then paste the same bodies into Test Pricing. Its notes say which part came out empty and why, for example no quantity could be read from the response body with measure value at path usage.credits.

The usual causes:

* The call was not charged. Only billable routes with a 2xx reply are charged, and only POST routes are billable by default. The row shows not billable or an error status. See [Which calls are charged](by-subject/bifrost/relays/bifrost-relays-routes.md).
* The units are read from the wrong body. Units Read From says Response body but the number is in the request, or the other way round.
* The path is wrong. Paths are case-sensitive and use dots: usage.credits, not Usage.Credits or usage/credits. For a list, use #, as in results.#.credits.
* The body is not read as JSON. Paths only work on JSON bodies, and a response is only read as JSON when its content type contains json. If the body is actually JSON but mislabeled (for example text/plain), fix the content type rather than switching measures — that keeps the billed quantity the same. For a body that genuinely isn't JSON, use Size of the whole body or Characters of the whole body instead, which changes what's billed.
* The reported cost is ignored. Ignore Reported Cost is on, so the API's own cost is not added.
* The route overrides the price. A route with an override badge sets its own price, and a field set to 0 there removes that part. Open the route's Pricing Override to check.
* A stream reported nothing. Only events that carry a mapped field are read, and a stream that is not server-sent events is not read at all unless it is priced by size. See [Streamed replies](by-subject/bifrost/relays/bifrost-relays-pricing.md).

Token counts never change the cost. They are only recorded on the row.

## Relay Logs is missing data

* No rows at all: Relay Logs need a log store. Without one, the page shows an error.
* A call has no row: the call was refused before access checks (unknown relay, no route, a 400 above). Fix the call, and the next one gets a row.
* No bodies on a row: content logging is off for that call, by the global setting, the virtual key or the project. The row says *Content logging has been disabled for this request*. The x-bf-disable-content-logging request header only has this effect when client.allow_per_request_content_storage_override is turned on (off by default) — with it off, a caller sending that header has no effect, and content is still stored. See [Content logging](by-subject/bifrost/features/bifrost-features-observability-content-logging.md).
* A body is missing: a binary body (audio, images) is not kept; text bodies are kept in full.
