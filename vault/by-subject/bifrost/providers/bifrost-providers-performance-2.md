---
title: "Performance Tuning: Initial Pool Size (Global)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/performance.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Performance Tuning: Initial Pool Size (Global)."
relates_to: ["bifrost-providers-performance", "bifrost-providers-performance-3"]
---

# Performance Tuning

> Source: https://docs.getbifrost.ai/providers/performance.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Performance Tuning: Initial Pool Size (Global).

## Initial Pool Size (Global)

**What it does:** Controls the number of pre-allocated objects in Bifrost's internal sync pools at startup. These pools recycle objects to reduce garbage collection overhead.

**Pooled Objects:**

* Channel messages (request wrappers)
* Response channels
* Error channels
* Stream channels
* Plugin pipelines
* Request objects

**Impact:**

* **Higher initial pool** = Less GC pressure during high traffic, more consistent latency, higher initial memory usage
* **Lower initial pool** = Lower initial memory footprint, may cause more allocations under load

**Default:** `5000` objects per pool

<Tabs>
  <Tab title="Gateway (config.json)">
    ```json theme={null}
    {
        "config": {
            "initial_pool_size": 10000,
            "drop_excess_requests": false
        }
    }
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    bifrostConfig := schemas.BifrostConfig{
        Account:            myAccount,
        InitialPoolSize:    10000, // Pre-warm pools with 10,000 objects
        DropExcessRequests: false,
    }

    client, err := bifrost.Init(ctx, bifrostConfig)
    ```
  </Tab>
</Tabs>

***

## Sizing Guidelines

### Concurrency & Buffer Size (Per Provider)

Configure these settings **per provider** based on the expected RPS for that specific provider:

| Provider RPS | Concurrency | Buffer Size |
| - | - | - |
| 100 | 100 | 150 |
| 500 | 500 | 750 |
| 1000 | 1000 | 1500 |
| 2500 | 2500 | 3750 |
| 5000 | 5000 | 7500 |
| 10000 | 10000 | 15000 |

<Info>
  **Example:** If you expect 2000 RPS to OpenAI and 500 RPS to Anthropic, configure OpenAI with `concurrency: 2000, buffer_size: 3000` and Anthropic with `concurrency: 500, buffer_size: 750`.
</Info>

**Formula:**

```
concurrency = expected_rps
buffer_size = 1.5 × expected_rps
```

This ratio ensures:

* Enough queue capacity to absorb traffic bursts
* Workers are never starved for work
* Backpressure is applied before memory exhaustion

### Initial Pool Size (Global)

Configure this setting based on **total RPS across all providers combined**:

| Total RPS (All Providers) | Initial Pool Size | Memory Estimate |
| - | - | - |
| 100 | 150 | \~50 MB |
| 500 | 750 | \~100 MB |
| 1000 | 1500 | \~200 MB |
| 2500 | 3750 | \~400 MB |
| 5000 | 7500 | \~800 MB |
| 10000 | 15000 | \~1.5 GB |

<Note>
  Memory estimates are approximate and vary based on request/response sizes, number of providers, and plugins. Monitor actual memory usage in your environment.
</Note>

**Formula:**

```
initial_pool_size = 1.5 × total_expected_rps
```

Additionally, ensure:

```
initial_pool_size >= max(buffer_size across all providers)
```

This ensures pools are pre-warmed to handle peak queue depths without runtime allocations.

***

## Multi-Node Deployments

When running multiple Bifrost instances behind a load balancer, **divide the per-node settings by the number of nodes** based on your total expected RPS.

## Formula

```
Per-Node Concurrency = Total Concurrency / Number of Nodes
Per-Node Buffer Size = Total Buffer Size / Number of Nodes
Per-Node Initial Pool Size = Total Initial Pool Size / Number of Nodes
```
