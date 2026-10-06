---
title: "Performance Tuning: Monitoring and Diagnostics"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/performance.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Performance Tuning: Monitoring and Diagnostics."
relates_to: ["bifrost-providers-performance", "bifrost-providers-performance-4"]
---

# Performance Tuning

> Source: https://docs.getbifrost.ai/providers/performance.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Performance Tuning: Monitoring and Diagnostics.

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

***

## Best Practices Summary

<CardGroup cols={2}>
  <Card title="Start Conservative" icon="shield">
    Begin with lower values and scale up based on observed performance. Over-provisioning wastes resources.
  </Card>

  <Card title="Monitor Continuously" icon="chart-line">
    Track queue depths, latencies, and error rates. Adjust settings based on real traffic patterns.
  </Card>

  <Card title="Match Provider Limits" icon="scale-balanced">
    Don't set concurrency higher than provider rate limits allow. You'll just get rate-limited.
  </Card>

  <Card title="Plan for Bursts" icon="bolt">
    Set buffer\_size to 1.5x concurrency to handle traffic spikes without dropping requests.
  </Card>
</CardGroup>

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

***

## Related Documentation

* **[Provider Configuration](../quickstart/gateway/provider-configuration)** - Complete provider setup guide
* **[Custom Providers](./custom-providers)** - Creating custom provider integrations
* **[Deployment](../deployment-guides/)** - Production deployment guides

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
