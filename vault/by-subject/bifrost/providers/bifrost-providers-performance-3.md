---
title: "Performance Tuning: Example: 10,000 RPS Across 4 Nodes"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/performance.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Performance Tuning: Example: 10,000 RPS Across 4 Nodes."
relates_to: ["bifrost-providers-performance", "bifrost-providers-performance-2", "bifrost-providers-performance-4"]
---

# Performance Tuning

> Source: https://docs.getbifrost.ai/providers/performance.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Performance Tuning: Example: 10,000 RPS Across 4 Nodes.

## Example: 10,000 RPS Across 4 Nodes

**Total capacity (aggregate across all 4 nodes):**

* Total RPS: 10,000 RPS
* Per-node RPS: \~2,500 RPS per node

**Single node settings for 10,000 RPS (if running on one node):**

* Concurrency: 10000
* Buffer Size: 15000
* Initial Pool Size: 15000

**Per-node settings (4 nodes, 10,000 RPS total):**

| Parameter | Total (Aggregate) | Per Node (4 nodes) |
| - | - | - |
| Concurrency | 10000 | 2500 |
| Buffer Size | 15000 | 3750 |
| Initial Pool Size | 15000 | 3750 |

<Tabs>
  <Tab title="Gateway (config.json)">
    ```json theme={null}
    {
        "config": {
            "initial_pool_size": 3750,
            "drop_excess_requests": false
        },
        "providers": {
            "openai": {
                "keys": [...],
                "concurrency_and_buffer_size": {
                    "concurrency": 2500,
                    "buffer_size": 3750
                }
            },
            "anthropic": {
                "keys": [...],
                "concurrency_and_buffer_size": {
                    "concurrency": 2500,
                    "buffer_size": 3750
                }
            }
        }
    }
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    const numNodes = 4

    func (a *MyAccount) GetConfigForProvider(provider schemas.ModelProvider) (*schemas.ProviderConfig, error) {
        // Total capacity divided by number of nodes
        // Total: 10,000 RPS across 4 nodes = 2,500 RPS per node
        return &schemas.ProviderConfig{
            NetworkConfig: schemas.DefaultNetworkConfig,
            ConcurrencyAndBufferSize: schemas.ConcurrencyAndBufferSize{
                Concurrency: 10000 / numNodes, // 2500 per node
                BufferSize:  15000 / numNodes, // 3750 per node
            },
        }, nil
    }

    // In main initialization
    bifrostConfig := schemas.BifrostConfig{
        Account:         myAccount,
        InitialPoolSize: 15000 / numNodes, // 3750 per node
    }
    ```
  </Tab>
</Tabs>

## Example: 10,000 RPS Across 4 Nodes (cont. 1)

<Tip>
  **Kubernetes Horizontal Pod Autoscaling:** When using HPA, configure settings for your minimum replica count. As pods scale up, each node handles a smaller portion of traffic. Consider using environment variables or ConfigMaps to dynamically adjust settings based on replica count.
</Tip>

***

## Provider-Specific Tuning

Different providers have different rate limits and latency characteristics. Tune each provider independently:

## Provider Rate Limit Considerations

| Provider | Typical Rate Limits | Recommended Concurrency | Notes |
| - | - | - | - |
| OpenAI | 500-10000 RPM (varies by tier) | 100-500 | Higher tiers support more concurrency |
| Anthropic | 1000-4000 RPM (varies by tier) | 50-200 | More conservative rate limits |
| Bedrock | Per-model limits | 100-300 | Check AWS quotas for your account |
| Azure OpenAI | Deployment-specific | 100-500 | Configure per-deployment |
| Vertex AI | Per-model quotas | 100-300 | Check GCP quotas |
| Groq | Very high throughput | 500-1000 | Designed for high concurrency |
| Ollama | Local resource bound | 10-50 | Limited by local GPU/CPU |
