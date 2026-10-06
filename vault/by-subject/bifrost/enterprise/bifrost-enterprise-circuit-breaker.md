---
title: "Circuit Breaker"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/circuit-breaker.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Circuit Breaker."
relates_to: ["bifrost-enterprise-circuit-breaker-2"]
---

# Circuit Breaker

> Source: https://docs.getbifrost.ai/enterprise/circuit-breaker.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Circuit Breaker.

> Automatic failover to a backup provider when a primary endpoint degrades, based on configurable HTTP response header signals.

## Overview

**Circuit Breaker** in Bifrost Enterprise automatically reroutes LLM requests to a fallback provider when a primary provider endpoint shows signs of degradation. Instead of letting throttled or degraded requests fail, Bifrost detects the signal in the response headers, opens the circuit, and transparently redirects subsequent requests to your configured fallback — until the cooldown window expires and the primary is retried.

### Key Features

| Feature | Description |
| - | - |
| **Header-based signals** | Trips on HTTP response headers returned by the provider — no latency heuristics or error-rate windows to tune |
| **Per-model failover** | Each policy targets a specific provider + model combination; other traffic is unaffected |
| **Per-key sub-circuits** | Optionally track state per API key so a single degraded key doesn't block healthy ones |
| **AND / OR operators** | Open the circuit when any signal matches (OR) or only when all match simultaneously (AND) |
| **Dynamic cooldown** | Read cooldown duration directly from a response header (e.g. `retry-after-ms`) or fall back to a configured static duration |

***

## How It Works

Every request that matches a circuit breaker policy passes through two hooks:

1. **Pre-request hook** — checks whether the circuit is open. If open, the request is immediately rerouted to the fallback provider and model. The original target is not contacted.
2. **Post-response hook** — evaluates the response headers from the primary target against the policy's condition. If the condition matches, the circuit opens for the configured cooldown duration.

The circuit closes automatically once the cooldown expires. The next request to the primary is a probe — if the signal fires again, the circuit reopens; otherwise it stays closed.

***

## Web UI

Navigate to **Circuit Breaker** in the Bifrost dashboard to create and manage policies.

<Frame>
  <img src="https://mintcdn.com/bifrost/84AklWcCzIy20Ws6/media/circuit-breaker/circuit-breaker-create.png?fit=max&auto=format&n=84AklWcCzIy20Ws6&q=85&s=15ae0097549f97e969c0ba010aef910f" alt="Create circuit breaker policy sheet showing provider, model, and signal configuration" width="3448" height="2150" data-path="media/circuit-breaker/circuit-breaker-create.png" />
</Frame>

## config.json

Add a `circuit_breaker_config` block at the root of your `config.json`:

```json theme={null}
{
  "circuit_breaker_config": {
    "policies": [
      {
        "name": "azure-ptu-spillover",
        "enabled": true,
        "primary_provider": "azure",
        "primary_model": "gpt-4o-ptu",
        "fallback_provider": "azure",
        "fallback_model": "gpt-4o-paygo",
        "condition": {
          "operator": "OR",
          "signals": [
            {
              "source": "response_header",
              "header_name": "X-Ms-Is-Spilled-Over",
              "header_value": "true"
            }
          ]
        },
        "default_cooldown": "30s"
      }
    ]
  }
}
```
