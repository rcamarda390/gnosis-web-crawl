---
title: "Circuit Breaker: Policy Properties"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/circuit-breaker.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Circuit Breaker: Policy Properties."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-circuit-breaker.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-circuit-breaker-3.md
---

# Circuit Breaker

> Source: https://docs.getbifrost.ai/enterprise/circuit-breaker.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Circuit Breaker: Policy Properties.

## Policy Properties

| Property | Type | Required | Default | Description |
| - | - | - | - | - |
| name | string | Yes | — | Unique name for this policy |
| enabled | boolean | No | true | When false, the policy is registered but all hooks skip it |
| primary_provider | string | Yes | — | Provider to monitor (e.g. azure, openai) |
| primary_model | string | Yes | — | Model name as it appears in requests (e.g. gpt-4o-ptu) |
| primary_key_ids | string\[] | No | [] | API key UUIDs to track individually. See Key-Level Sub-Circuits |
| fallback_provider | string | Yes | — | Provider to route to when the circuit is open |
| fallback_model | string | Yes | — | Model to request from the fallback provider |
| condition | object | Yes | — | Signal condition that opens the circuit. See Signals |
| default_cooldown | string | No | 30s | How long to keep the circuit open. Accepts a Go duration string: 30s, 5m, 1h. See Cooldown |
| cooldown_header | string | No | — | Response header name to read the cooldown duration from (in milliseconds). Falls back to default_cooldown when absent or unparsable. See Cooldown |

## Condition Properties

| Property | Type | Required | Default | Description |
| - | - | - | - | - |
| operator | OR \| AND | No | OR | How multiple signals are combined. OR opens the circuit when any signal matches; AND requires all signals to match simultaneously |
| signals | Signal\[] | Yes | — | List of response signals to evaluate. At least one required |

## Signal Properties

| Property | Type | Required | Description |
| - | - | - | - |
| source | response_header | Yes | What part of the HTTP response to inspect. Currently only response_header is supported |
| header_name | string | Yes | HTTP response header name to inspect (case-insensitive) |
| header_value | string | No | Trips when the header value exactly equals this string (case-insensitive). Mutually exclusive with header_contains |
| header_contains | string | No | Trips when the header value contains this substring (case-insensitive). Mutually exclusive with header_value. If neither is set, the signal trips whenever the header is present |

## Signals

Signals define what Bifrost watches for in the provider's HTTP response. Each signal inspects a single response header using one of three match modes:

| Match Mode | Config | Trips when… |
| - | - | - |
| Exists | Only header_name set | The header is present in the response, regardless of value |
| Equals | header_name + header_value | The header value exactly matches (case-insensitive) |
| Contains | header_name + header_contains | The header value contains the substring (case-insensitive) |

## Key-Level Sub-Circuits

By default, a policy uses a single shared circuit for all API keys serving the configured primary provider and model. If one key is degraded, the circuit opens and *all* requests to that provider+model route to the fallback — even requests that could have been served by a healthy key.

Set primary_key_ids to a list of key UUIDs to enable per-key tracking:

```json theme={null}
{
  "primary_key_ids": ["key-uuid-1", "key-uuid-2", "key-uuid-3"]
}
```

With sub-circuits, each key gets its own circuit state. The main circuit opens only when all listed keys have tripped. Until that point, healthy keys continue to receive traffic while degraded keys are excluded.

## Cooldown

When the circuit opens, Bifrost blocks the primary provider for a cooldown duration before probing it again.

### Static cooldown

Set default_cooldown to a Go duration string. The circuit stays open for exactly this duration:

```json theme={null}
{ "default_cooldown": "30s" }
```

Valid units: ns, us, ms, s, m, h.

### Header-driven cooldown

Some providers return a header telling clients how long to back off. Set cooldown_header to read that value (expected in milliseconds):

```json theme={null}
{
  "cooldown_header": "retry-after-ms",
  "default_cooldown": "30s"
}
```

When retry-after-ms is present and parsable, Bifrost uses its value as the cooldown. If the header is absent or cannot be parsed, default_cooldown is used as the fallback.
