---
title: "Relays: See every call"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Relays: See every call."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-overview.md
---

# Relays

> Source: https://docs.getbifrost.ai/relays/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Relays: See every call.

## See every call

Every relayed call is listed under Observability → Relay Logs, a log page of its own next to LLM Logs and MCP Logs.

Relay Logs with totals, a request volume chart and one row per relayed call

Each row shows the relay, the method and path, the route that matched, the status, how long the call took, the units billed and the cost. Use the filters on the left to narrow by relay, status, method, billable or not, cost, virtual key, team or customer. Export CSV downloads the current view. Bodies and headers are left out of the export.

Select a row to open its details, including how the cost was worked out. Request and response bodies, including streamed replies, are kept in full, unless [content logging](by-subject/bifrost/features/bifrost-features-observability-content-logging.md) is turned off for that request; a binary body (audio, images) is not kept. To query the same data over the API, see the [API reference](https://docs.getbifrost.ai/api-reference/relays/get-relay-logs.md).

## Next steps

> [card] [Create a relay](by-subject/bifrost/relays/bifrost-relays-configuration.md)
>
> Base URL, credential, extra headers, timeouts and proxy.

> [card] [Routes](by-subject/bifrost/relays/bifrost-relays-routes.md)
>
> Which operations callers may use, which are charged, and which stream.

> [card] [Pricing](by-subject/bifrost/relays/bifrost-relays-pricing.md)
>
> How each call is priced, with examples and a way to test.

> [card] [Troubleshooting](by-subject/bifrost/relays/bifrost-relays-troubleshooting.md)
>
> What each error means and how to fix it.
