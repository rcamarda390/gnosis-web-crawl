---
title: "Performance Tuning: Queue Overflow Handling"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/performance.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Performance Tuning: Queue Overflow Handling."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-performance.md
  - by-subject/bifrost/providers/bifrost-providers-performance-3.md
---

# Performance Tuning

> Source: https://docs.getbifrost.ai/providers/performance.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Performance Tuning: Queue Overflow Handling.

## Queue Overflow Handling

When the provider queue reaches capacity, Bifrost's behavior is controlled by drop_excess_requests:

### Blocking Mode (Default)

```json theme={null}
{
    "config": {
        "drop_excess_requests": false
    }
}
```

* New requests wait until queue space is available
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

* New requests are immediately rejected when queue is full
* Returns error: "request dropped: queue is full"
* Maintains consistent latency for accepted requests
* Suitable for real-time applications where stale requests are useless

> [!TIP]
>
> Best Practice: Use drop_excess_requests: true with buffer sizes at 1.5x concurrency for production workloads. This prevents memory exhaustion while still handling reasonable traffic bursts.

## Monitoring and Diagnostics

### Key Metrics to Monitor

| Metric | Healthy Range | Action if Exceeded |
| - | - | - |
| Queue depth | \< 50% of buffer\_size | Increase buffer or concurrency |
| Request latency (p99) | \< 2x average | Check provider rate limits |
| Dropped requests | 0 | Increase buffer\_size |
| Memory usage | Stable | Reduce pool/buffer sizes |
| Goroutine count | Stable | Check for goroutine leaks |

### Health Check Endpoint

The Gateway exposes health and metrics endpoints:

```bash theme={null}
# Health check
curl http://localhost:8080/health

# Prometheus metrics
curl http://localhost:8080/metrics
```

## Best Practices Summary

> [card] Start Conservative
>
> Begin with lower values and scale up based on observed performance. Over-provisioning wastes resources.

> [card] Monitor Continuously
>
> Track queue depths, latencies, and error rates. Adjust settings based on real traffic patterns.

> [card] Match Provider Limits
>
> Don't set concurrency higher than provider rate limits allow. You'll just get rate-limited.

> [card] Plan for Bursts
>
> Set buffer\_size to 1.5x concurrency to handle traffic spikes without dropping requests.

### Quick Reference

```
// Formula
concurrency      = expected_rps
buffer_size      = 1.5 × expected_rps
initial_pool_size = 1.5 × total_rps (across all providers)

// Example: 500 RPS per provider, 2 providers (1000 total RPS)
concurrency: 500, buffer_size: 750, initial_pool_size: 1500

// Example: 2000 RPS per provider, 3 providers (6000 total RPS)
concurrency: 2000, buffer_size: 3000, initial_pool_size: 9000

// Multi-node formula
per_node_value = total_value / number_of_nodes
```

## Related Documentation

* [Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) - Complete provider setup guide
* [Custom Providers](by-subject/bifrost/providers/bifrost-providers-custom-providers.md) - Creating custom provider integrations
* [Deployment](https://docs.getbifrost.ai/deployment-guides/) - Production deployment guides
