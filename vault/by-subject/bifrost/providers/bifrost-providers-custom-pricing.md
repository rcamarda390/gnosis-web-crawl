---
title: "Custom Pricing"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-pricing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Custom Pricing."
relates_to: ["bifrost-providers-custom-pricing-2"]
---

# Custom Pricing

> Source: https://docs.getbifrost.ai/providers/custom-pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Custom Pricing.

> Set custom rates for any model across global or virtual key scopes, optionally narrowed to a specific provider or key.

## Overview

Bifrost computes request costs using a built-in pricing catalog that is automatically synced from a remote datasheet. **Custom Pricing** lets you override those catalog prices at runtime without redeploying, applying your own rates for any model across any combination of provider, key, and virtual key scopes.

**Key capabilities:**

* **Scoped overrides** - apply prices globally or narrow them to a specific provider, provider key, virtual key, or user
* **Pattern matching** - target an exact model name or a wildcard prefix (e.g. `gpt-4*`)
* **Request type filtering** - restrict an override to one or more specific operations (chat, embeddings, image generation, etc.); at least one request type is required
* **Hierarchical resolution** - the most-specific matching override always wins; broader scopes act as fallbacks

***

## Pricing data source

Before configuring overrides, Bifrost needs a pricing catalog to work from. By default it ships with built-in prices and syncs them every 24 hours. You can point it at a custom pricing URL if you maintain your own datasheet.

<Tabs group="pricing-source">
  <Tab title="Web UI">
    1. Navigate to **Models** in the sidebar
    2. Click the **Pricing Settings** tab
    3. Enter your pricing datasheet URL in the **Pricing Datasheet URL** field
    4. Set the **Pricing Sync Interval** (in hours)
    5. Click **Save**
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "framework": {
        "pricing": {
          "pricing_url": "https://your-host/pricing.json",
          "model_parameters_url": "https://your-host/model-parameters.json",
          "pricing_sync_interval": 86400
        }
      }
    }
    ```

    `file://` URLs are also supported for loading datasheets from the local filesystem:

    ```json theme={null}
    "pricing_url": "file:///opt/bifrost/pricing.json"
    ```

    | Field | Type | Required | Default | Description |
    | - | - | - | - | - |
    | `pricing_url` | string (URI) | No | built-in | URL of the pricing datasheet. Supports `http://`, `https://`, and `file://` |
    | `model_parameters_url` | string (URI) | No | built-in | URL of the model parameters datasheet. Supports `http://`, `https://`, and `file://` |
    | `pricing_sync_interval` | integer | No | `86400` | Sync interval in seconds. Minimum `3600` (1 hour) |
  </Tab>
</Tabs>

***
