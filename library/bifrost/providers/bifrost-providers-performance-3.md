---
title: "Performance Tuning: Provider-Specific Tuning"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/performance.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Performance Tuning: Provider-Specific Tuning."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-performance.md
  - by-subject/bifrost/providers/bifrost-providers-performance-2.md
  - by-subject/bifrost/providers/bifrost-providers-performance-4.md
---

# Performance Tuning

> Source: https://docs.getbifrost.ai/providers/performance.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Performance Tuning: Provider-Specific Tuning.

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

## Example: Mixed Provider Configuration

> [tab] Gateway (config.json)
>
> ```json theme={null}
> {
>     "providers": {
>         "openai": {
>             "keys": [...],
>             "concurrency_and_buffer_size": {
>                 "concurrency": 200,
>                 "buffer_size": 1000
>             }
>         },
>         "anthropic": {
>             "keys": [...],
>             "concurrency_and_buffer_size": {
>                 "concurrency": 100,
>                 "buffer_size": 500
>             }
>         },
>         "groq": {
>             "keys": [...],
>             "concurrency_and_buffer_size": {
>                 "concurrency": 500,
>                 "buffer_size": 2500
>             }
>         },
>         "ollama": {
>             "keys": [...],
>             "concurrency_and_buffer_size": {
>                 "concurrency": 20,
>                 "buffer_size": 100
>             }
>         }
>     }
> }
> ```

## Example: Mixed Provider Configuration (cont. 1)

> [tab] Go SDK
>
> ```go theme={null}
> func (a *MyAccount) GetConfigForProvider(provider schemas.ModelProvider) (*schemas.ProviderConfig, error) {
>     switch provider {
>     case schemas.OpenAI:
>         return &schemas.ProviderConfig{
>             NetworkConfig: schemas.DefaultNetworkConfig,
>             ConcurrencyAndBufferSize: schemas.ConcurrencyAndBufferSize{
>                 Concurrency: 200,
>                 BufferSize:  1000,
>             },
>         }, nil
>     case schemas.Anthropic:
>         return &schemas.ProviderConfig{
>             NetworkConfig: schemas.DefaultNetworkConfig,
>             ConcurrencyAndBufferSize: schemas.ConcurrencyAndBufferSize{
>                 Concurrency: 100,
>                 BufferSize:  500,
>             },
>         }, nil
>     case schemas.Groq:
>         return &schemas.ProviderConfig{
>             NetworkConfig: schemas.DefaultNetworkConfig,
>             ConcurrencyAndBufferSize: schemas.ConcurrencyAndBufferSize{
>                 Concurrency: 500,
>                 BufferSize:  2500,
>             },
>         }, nil
>     case schemas.Ollama:
>         return &schemas.ProviderConfig{
>             NetworkConfig: schemas.DefaultNetworkConfig,
>             ConcurrencyAndBufferSize: schemas.ConcurrencyAndBufferSize{
>                 Concurrency: 20,
>                 BufferSize:  100,
>             },
>         }, nil
>     default:
>         return &schemas.ProviderConfig{
>             NetworkConfig:            schemas.DefaultNetworkConfig,
>             ConcurrencyAndBufferSize: schemas.DefaultConcurrencyAndBufferSize,
>         }, nil
>     }
> }
> ```
