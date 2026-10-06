---
title: "Performance Tuning"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/performance.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Performance Tuning."
relates_to: ["bifrost-providers-performance-2"]
---

# Performance Tuning

> Source: https://docs.getbifrost.ai/providers/performance.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Performance Tuning.

> Optimize Bifrost for high throughput with concurrency, buffer sizing, and memory pool configuration

## Overview

Bifrost provides three key performance configuration parameters that control throughput, memory usage, and request handling behavior:

| Parameter | Scope | Default | Description |
| - | - | - | - |
| **Concurrency** | Per Provider | 1000 | Number of worker goroutines processing requests simultaneously |
| **Buffer Size** | Per Provider | 5000 | Maximum requests that can be queued before blocking/dropping |
| **Initial Pool Size** | Global | 5000 | Pre-allocated objects in sync pools to reduce GC pressure |

<Info>
  These defaults are suitable for most production deployments handling up to \~5000 RPS. For higher throughput or constrained environments, tuning these parameters can significantly improve performance.
</Info>

***

## Concurrency (Per Provider)

**What it does:** Controls two aspects of provider performance:

1. **Worker Goroutines:** The number of goroutines that process requests for each provider. Each worker pulls requests from the provider's queue and executes them against the provider's API.
2. **Provider Pool Pre-warming:** Pre-allocates provider-specific response objects (e.g., `AnthropicMessageResponse`, `OpenAIResponse`) in sync pools to reduce allocations during request handling.

**Impact:**

* **Higher concurrency** = More parallel requests to the provider, higher throughput, more pre-allocated response objects
* **Lower concurrency** = Fewer parallel requests, lower resource usage, respects provider rate limits

**Default:** `1000` workers per provider

<Tabs>
  <Tab title="Gateway (config.json)">
    ```json theme={null}
    {
        "providers": {
            "openai": {
                "keys": [...],
                "concurrency_and_buffer_size": {
                    "concurrency": 100,
                    "buffer_size": 500
                }
            }
        }
    }
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    func (a *MyAccount) GetConfigForProvider(provider schemas.ModelProvider) (*schemas.ProviderConfig, error) {
        return &schemas.ProviderConfig{
            NetworkConfig: schemas.DefaultNetworkConfig,
            ConcurrencyAndBufferSize: schemas.ConcurrencyAndBufferSize{
                Concurrency: 100, // 100 concurrent workers
                BufferSize:  500, // 500 request queue capacity
            },
        }, nil
    }
    ```
  </Tab>
</Tabs>

## Buffer Size (Per Provider)

**What it does:** Sets the capacity of the buffered channel (queue) for each provider. Incoming requests are queued here before being picked up by workers.

**Impact:**

* **Larger buffer** = More requests can be queued during traffic spikes, handles burst traffic better
* **Smaller buffer** = Lower memory footprint, faster backpressure signals to clients

**Default:** `5000` requests per provider queue

**Queue Full Behavior:** Controlled by `drop_excess_requests`:

* `false` (default): New requests block until queue space is available
* `true`: New requests are immediately dropped with an error when queue is full

<Warning>
  **Constraint:** Buffer size must be greater than or equal to concurrency. If `concurrency > buffer_size`, provider setup will fail.
</Warning>
