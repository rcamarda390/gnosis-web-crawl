---
title: "Performance Tuning: Example: Mixed Provider Configuration"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/performance.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Performance Tuning: Example: Mixed Provider Configuration."
relates_to: ["bifrost-providers-performance", "bifrost-providers-performance-3", "bifrost-providers-performance-5"]
---

# Performance Tuning

> Source: https://docs.getbifrost.ai/providers/performance.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Performance Tuning: Example: Mixed Provider Configuration.

## Example: Mixed Provider Configuration

<Tabs>
  <Tab title="Gateway (config.json)">
    ```json theme={null}
    {
        "providers": {
            "openai": {
                "keys": [...],
                "concurrency_and_buffer_size": {
                    "concurrency": 200,
                    "buffer_size": 1000
                }
            },
            "anthropic": {
                "keys": [...],
                "concurrency_and_buffer_size": {
                    "concurrency": 100,
                    "buffer_size": 500
                }
            },
            "groq": {
                "keys": [...],
                "concurrency_and_buffer_size": {
                    "concurrency": 500,
                    "buffer_size": 2500
                }
            },
            "ollama": {
                "keys": [...],
                "concurrency_and_buffer_size": {
                    "concurrency": 20,
                    "buffer_size": 100
                }
            }
        }
    }
    ```
  </Tab>

## Example: Mixed Provider Configuration (cont. 1)

  <Tab title="Go SDK">
    ```go theme={null}
    func (a *MyAccount) GetConfigForProvider(provider schemas.ModelProvider) (*schemas.ProviderConfig, error) {
        switch provider {
        case schemas.OpenAI:
            return &schemas.ProviderConfig{
                NetworkConfig: schemas.DefaultNetworkConfig,
                ConcurrencyAndBufferSize: schemas.ConcurrencyAndBufferSize{
                    Concurrency: 200,
                    BufferSize:  1000,
                },
            }, nil
        case schemas.Anthropic:
            return &schemas.ProviderConfig{
                NetworkConfig: schemas.DefaultNetworkConfig,
                ConcurrencyAndBufferSize: schemas.ConcurrencyAndBufferSize{
                    Concurrency: 100,
                    BufferSize:  500,
                },
            }, nil
        case schemas.Groq:
            return &schemas.ProviderConfig{
                NetworkConfig: schemas.DefaultNetworkConfig,
                ConcurrencyAndBufferSize: schemas.ConcurrencyAndBufferSize{
                    Concurrency: 500,
                    BufferSize:  2500,
                },
            }, nil
        case schemas.Ollama:
            return &schemas.ProviderConfig{
                NetworkConfig: schemas.DefaultNetworkConfig,
                ConcurrencyAndBufferSize: schemas.ConcurrencyAndBufferSize{
                    Concurrency: 20,
                    BufferSize:  100,
                },
            }, nil
        default:
            return &schemas.ProviderConfig{
                NetworkConfig:            schemas.DefaultNetworkConfig,
                ConcurrencyAndBufferSize: schemas.DefaultConcurrencyAndBufferSize,
            }, nil
        }
    }
    ```
  </Tab>
</Tabs>

***

## Queue Overflow Handling

When the provider queue reaches capacity, Bifrost's behavior is controlled by `drop_excess_requests`:

### Blocking Mode (Default)

```json theme={null}
{
    "config": {
        "drop_excess_requests": false
    }
}
```

* New requests **wait** until queue space is available
* Ensures no requests are lost
* May increase latency during high load
* Suitable for critical workloads where every request matters

### Drop Mode

```json theme={null}
{
    "config": {
        "drop_excess_requests": true
    }
}
```

* New requests are **immediately rejected** when queue is full
* Returns error: `"request dropped: queue is full"`
* Maintains consistent latency for accepted requests
* Suitable for real-time applications where stale requests are useless

<Tip>
  **Best Practice:** Use `drop_excess_requests: true` with buffer sizes at 1.5x concurrency for production workloads. This prevents memory exhaustion while still handling reasonable traffic bursts.
</Tip>

***
