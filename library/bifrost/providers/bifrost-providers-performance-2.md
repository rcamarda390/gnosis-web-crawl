---
title: "Performance Tuning: Sizing Guidelines"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/performance.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Performance Tuning: Sizing Guidelines."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-performance.md
  - by-subject/bifrost/providers/bifrost-providers-performance-3.md
---

# Performance Tuning

> Source: https://docs.getbifrost.ai/providers/performance.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Performance Tuning: Sizing Guidelines.

## Sizing Guidelines

### Concurrency & Buffer Size (Per Provider)

Configure these settings per provider based on the expected RPS for that specific provider:

| Provider RPS | Concurrency | Buffer Size |
| - | - | - |
| 100 | 100 | 150 |
| 500 | 500 | 750 |
| 1000 | 1000 | 1500 |
| 2500 | 2500 | 3750 |
| 5000 | 5000 | 7500 |
| 10000 | 10000 | 15000 |

> [!NOTE]
>
> Example: If you expect 2000 RPS to OpenAI and 500 RPS to Anthropic, configure OpenAI with concurrency: 2000, buffer_size: 3000 and Anthropic with concurrency: 500, buffer_size: 750.

Formula:

```
concurrency = expected_rps
buffer_size = 1.5 × expected_rps
```

This ratio ensures:

* Enough queue capacity to absorb traffic bursts
* Workers are never starved for work
* Backpressure is applied before memory exhaustion

### Initial Pool Size (Global)

Configure this setting based on total RPS across all providers combined:

| Total RPS (All Providers) | Initial Pool Size | Memory Estimate |
| - | - | - |
| 100 | 150 | \~50 MB |
| 500 | 750 | \~100 MB |
| 1000 | 1500 | \~200 MB |
| 2500 | 3750 | \~400 MB |
| 5000 | 7500 | \~800 MB |
| 10000 | 15000 | \~1.5 GB |

> [!NOTE]
>
> Memory estimates are approximate and vary based on request/response sizes, number of providers, and plugins. Monitor actual memory usage in your environment.

Formula:

```
initial_pool_size = 1.5 × total_expected_rps
```

Additionally, ensure:

```
initial_pool_size >= max(buffer_size across all providers)
```

This ensures pools are pre-warmed to handle peak queue depths without runtime allocations.

## Multi-Node Deployments

When running multiple Bifrost instances behind a load balancer, divide the per-node settings by the number of nodes based on your total expected RPS.

## Formula

```
Per-Node Concurrency = Total Concurrency / Number of Nodes
Per-Node Buffer Size = Total Buffer Size / Number of Nodes
Per-Node Initial Pool Size = Total Initial Pool Size / Number of Nodes
```

## Example: 10,000 RPS Across 4 Nodes

Total capacity (aggregate across all 4 nodes):

* Total RPS: 10,000 RPS
* Per-node RPS: \~2,500 RPS per node

Single node settings for 10,000 RPS (if running on one node):

* Concurrency: 10000
* Buffer Size: 15000
* Initial Pool Size: 15000

Per-node settings (4 nodes, 10,000 RPS total):

| Parameter | Total (Aggregate) | Per Node (4 nodes) |
| - | - | - |
| Concurrency | 10000 | 2500 |
| Buffer Size | 15000 | 3750 |
| Initial Pool Size | 15000 | 3750 |

> [tab] Gateway (config.json)
>
> ```json theme={null}
> {
>     "config": {
>         "initial_pool_size": 3750,
>         "drop_excess_requests": false
>     },
>     "providers": {
>         "openai": {
>             "keys": [...],
>             "concurrency_and_buffer_size": {
>                 "concurrency": 2500,
>                 "buffer_size": 3750
>             }
>         },
>         "anthropic": {
>             "keys": [...],
>             "concurrency_and_buffer_size": {
>                 "concurrency": 2500,
>                 "buffer_size": 3750
>             }
>         }
>     }
> }
> ```

> [tab] Go SDK
>
> ```go theme={null}
> const numNodes = 4
>
> func (a *MyAccount) GetConfigForProvider(provider schemas.ModelProvider) (*schemas.ProviderConfig, error) {
>     // Total capacity divided by number of nodes
>     // Total: 10,000 RPS across 4 nodes = 2,500 RPS per node
>     return &schemas.ProviderConfig{
>         NetworkConfig: schemas.DefaultNetworkConfig,
>         ConcurrencyAndBufferSize: schemas.ConcurrencyAndBufferSize{
>             Concurrency: 10000 / numNodes, // 2500 per node
>             BufferSize:  15000 / numNodes, // 3750 per node
>         },
>     }, nil
> }
>
> // In main initialization
> bifrostConfig := schemas.BifrostConfig{
>     Account:         myAccount,
>     InitialPoolSize: 15000 / numNodes, // 3750 per node
> }
> ```

## Example: 10,000 RPS Across 4 Nodes (cont. 1)

> [!TIP]
>
> Kubernetes Horizontal Pod Autoscaling: When using HPA, configure settings for your minimum replica count. As pods scale up, each node handles a smaller portion of traffic. Consider using environment variables or ConfigMaps to dynamically adjust settings based on replica count.
