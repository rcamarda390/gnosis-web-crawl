---
title: "Routes: Force fields in the request body (cont. 3)"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/routes.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routes: Force fields in the request body (cont. 3)."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-routes.md
  - by-subject/bifrost/relays/bifrost-relays-routes-4.md
  - by-subject/bifrost/relays/bifrost-relays-routes-6.md
---

# Routes

> Source: https://docs.getbifrost.ai/relays/routes.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routes: Force fields in the request body (cont. 3).

## Force fields in the request body (cont. 3)

> [!WARNING]
>
> Do not put credentials in body overrides. Values are stored as plain text, returned by the relays API to anyone who can read the relay, and recorded in Relay Logs with the request body. If the API also accepts its key in a header or the query string, use the relay's [credential](by-subject/bifrost/relays/bifrost-relays-configuration.md) there instead.

To stop forcing a field everywhere, remove it from the relay. To leave the relay's fields out of one route, turn off Apply the Relay's Enforced Fields on that route ("inherit_body_overrides": false). The route then sends only its own fields, or the caller's body unchanged if it has none. This is for a route the relay's fields would break, such as an endpoint that refuses a field it does not know:

```json theme={null}
{ "method": "POST", "path": "/usage", "inherit_body_overrides": false }
```

The switch is shown only when the relay enforces at least one field.

## Which calls are charged

A call is charged only when both of these are true:

1. Its route is billable.
2. The API answers with a 2xx status.

By default only POST routes are billable. For most APIs, GET and HEAD read or list things, and PUT, PATCH and DELETE change settings or clean up, so they are usually free. Turn on Billable (billable: true) for any other method the API charges for, and turn it off to forward a POST for free.

A call that is not charged still counts as one request against the caller's request rate limit. A call that never reached the API (for example, the API could not be reached) counts nothing.

## Turn a route off

Switch off Enabled in the route table (enabled: false in config.json and Helm) to refuse a route without deleting it.

The route table with the disabled DELETE /results/\* route highlighted

A disabled route still matches, so its calls are refused with 404 instead of falling through to a broader route below it. Here, callers can read results with GET /results/* but cannot delete them, because DELETE /results/* is switched off.

## Route IDs

Every route has a stable id, a lowercase UUID that Bifrost assigns when the route is added. [Relay access](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) names routes by this ID, so a virtual key, access profile or project can be allowed some routes of a relay and not others.

* Dashboard and API - [Get relay](https://docs.getbifrost.ai/api-reference/relays/get-relay.md) returns each route's id. On [Update relay](https://docs.getbifrost.ai/api-reference/relays/update-relay.md), send a route's id back to keep it. A route sent without one keeps the ID of the stored route with the same method, path and headers, as in config.json, and gets a new ID when none matches. An ID that is not one of the relay's routes is refused with 400.
* config.json and Helm - A route without an id keeps the ID of the stored route with the same method, path and headers. Pin an id yourself when a grant in the same file needs to name the route:

```json theme={null}
{
  "relays": [
    {
      "name": "textract",
      "base_url": "https://textract.us-east-1.amazonaws.com",
      "routes": [
        { "id": "6f1c2a9e-3b4d-4e5f-8a7b-9c0d1e2f3a4b", "method": "POST", "path": "/", "headers": { "X-Amz-Target": "Textract.AnalyzeDocument" } }
      ]
    }
  ],
  "governance": {
    "virtual_keys": [
      {
        "id": "vk-docs",
        "name": "docs-pipeline",
        "relay_configs": [{ "relay_name": "textract", "routes": ["6f1c2a9e-3b4d-4e5f-8a7b-9c0d1e2f3a4b"] }]
      }
    ]
  }
}
```

Deleting a route removes it from every grant that names it. A grant left with no routes is removed.
