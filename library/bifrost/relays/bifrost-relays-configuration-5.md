---
title: "Create a relay: All fields"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Create a relay: All fields."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-configuration.md
  - by-subject/bifrost/relays/bifrost-relays-configuration-4.md
---

# Create a relay

> Source: https://docs.getbifrost.ai/relays/configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Create a relay: All fields.

## All fields

| Field | Required | Description |
| - | - | - |
| name | Yes | Address of the relay: /relay/{name}. Pattern ^[A-Za-z0-9._-]{1,64}$. Cannot be changed. |
| base_url | Yes | Full http(s) URL every call is sent under. |
| description | No | Shown in the relay list. |
| auth | No | How Bifrost signs in: type, plus header_name and value_prefix (custom header), query_param (query parameter) or aws.service (AWS SigV4). Defaults to bearer. |
| credential | No | value for bearer, custom header, query parameter and basic auth. aws for AWS SigV4: region (required), access_key, secret_key, session_token, role_arn, external_id, session_name. Leave out for none. |
| extra_headers | No | Headers added to every call. See Extra headers. |
| network | No | See Network. |
| proxy_config | No | See Proxy. |
| routes | No | The operations callers may use. See [Routes](by-subject/bifrost/relays/bifrost-relays-routes.md). |
| skip_route_check | No | Forward calls that match no route. See [Relay any path](by-subject/bifrost/relays/bifrost-relays-routes.md). Default false. |
| streaming | No | paths that always stream. See [Streaming](by-subject/bifrost/relays/bifrost-relays-routes.md). |
| usage | No | The relay's pricing. See [Pricing](by-subject/bifrost/relays/bifrost-relays-pricing.md). |
| ignore_upstream_cost | No | Ignore a cost the API reports. See [Cost the API reports](by-subject/bifrost/relays/bifrost-relays-pricing.md). Default false. |
| body_overrides | No | Fields set in every request body, whatever the caller sent. See [Force fields in the request body](by-subject/bifrost/relays/bifrost-relays-routes.md). |

## Next steps

* [Routes](by-subject/bifrost/relays/bifrost-relays-routes.md): list the operations callers may use.
* [Pricing](by-subject/bifrost/relays/bifrost-relays-pricing.md): put a price on each call.
* [Virtual keys: relay access](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md): let a key call the relay.
