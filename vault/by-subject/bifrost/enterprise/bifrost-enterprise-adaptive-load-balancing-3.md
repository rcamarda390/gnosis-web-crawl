---
title: "Adaptive Load Balancing: Configuration"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-load-balancing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Adaptive Load Balancing: Configuration."
relates_to: ["bifrost-enterprise-adaptive-load-balancing", "bifrost-enterprise-adaptive-load-balancing-2", "bifrost-enterprise-adaptive-load-balancing-4"]
---

# Adaptive Load Balancing

> Source: https://docs.getbifrost.ai/enterprise/adaptive-load-balancing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Adaptive Load Balancing: Configuration.

## Configuration

Adaptive load balancing ships **pre-tuned** - the scoring weights, thresholds, and recovery timings are not user-configurable by design. The operator controls are five switches:

| Setting | Default | Effect |
| - | - | - |
| **Provider selection** (`direction_selection_enabled`) | On | Whether the system picks the provider (Level 1). A request that already carries a provider keeps it as the primary. Off ⇒ Level 1 leaves the request's provider and fallback list untouched (key selection is toggled separately). |
| **Key selection** (`route_selection_enabled`) | On | Whether per-key (Level 2) selection is adaptive. Off ⇒ keys are chosen by static weighted-random (metrics are still tracked). |
| **Append fallbacks to pinned requests** (`append_fallbacks_to_pinned`) | Off | A request that already carries a provider still gets the healthy providers eligible for its model appended as fallbacks behind any it configured (with pruning and model normalization applied). Off ⇒ a pinned request passes through untouched, apart from re-routing below. |
| **Re-route failed providers** (`reroute_failed_directions`) | Off | If a pinned provider's direction is circuit-broken, re-route the request to a healthy provider for the same model. When no healthier provider exists, the pinned provider is kept. |
| **Prune failed fallbacks** (`prune_failed_fallbacks`) | Off | Drop circuit-broken providers from a request's configured fallback list. |

The two selection switches default **on**; the three pinned/failed-direction behaviors are **opt-in**. All five take effect live (no restart) and propagate across the cluster.

All five switches can be changed from the dashboard, via the API, or in `config.json`.

<Tabs>
  <Tab title="Web UI">
    The load balancer settings page exposes the five switches; changes apply immediately across the cluster.

## Configuration (cont. 1)

    <Frame>
      <img src="https://mintcdn.com/bifrost/6nZqlee9NE3mBBjD/media/ui-load-balancing-settings.png?fit=max&auto=format&n=6nZqlee9NE3mBBjD&q=85&s=33ab3c7aae7565133043c88beef97bbd" alt="Load Balancer Settings" width="3492" height="2366" data-path="media/ui-load-balancing-settings.png" />
    </Frame>
  </Tab>

  <Tab title="API">
    Read and update the settings through `/api/load-balancer-config`:

    ```bash theme={null}
    # Read the current settings
    curl http://localhost:8080/api/load-balancer-config

    # Update the settings - always send all five fields
    curl -X PUT http://localhost:8080/api/load-balancer-config \
      -H "Content-Type: application/json" \
      -d '{
        "direction_selection_enabled": true,
        "route_selection_enabled": true,
        "append_fallbacks_to_pinned": false,
        "reroute_failed_directions": true,
        "prune_failed_fallbacks": false
      }'
    ```

    The update is persisted, applied to the running nodes immediately, and broadcast to cluster peers.

    <Warning>
      The `PUT` body is a full replacement, not a patch: any field omitted from the request body is set to `false`. Always send all five fields - sending only the field you want to change silently turns off the others (including the default-on selection switches).
    </Warning>
  </Tab>

  <Tab title="config.json">
    Add a top-level `load_balancer_config` block:

    ```json theme={null}
    {
      "load_balancer_config": {
        "direction_selection_enabled": true,
        "route_selection_enabled": true,
        "append_fallbacks_to_pinned": false,
        "reroute_failed_directions": true,
        "prune_failed_fallbacks": false
      }
    }
    ```

    Unlike the API, this block is presence-aware: omitted fields keep their current values, so you only need to list the switches you want to change. Settings saved through the dashboard or the API take precedence over `config.json` values.
  </Tab>
</Tabs>
