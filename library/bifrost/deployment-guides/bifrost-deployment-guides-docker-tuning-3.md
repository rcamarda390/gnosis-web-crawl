---
title: "Docker Performance Tuning: Bifrost Application Settings"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/docker-tuning.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Docker Performance Tuning: Bifrost Application Settings."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-docker-tuning.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-docker-tuning-2.md
---

# Docker Performance Tuning

> Source: https://docs.getbifrost.ai/deployment-guides/docker-tuning.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Docker Performance Tuning: Bifrost Application Settings.

## Bifrost Application Settings

Align Bifrost's internal settings with your container resources:

### Concurrency and Buffer Size

Configure per provider in config.json:

```json theme={null}
{
  "providers": {
    "openai": {
      "concurrency_and_buffer_size": {
        "concurrency": 1000,
        "buffer_size": 1500
      }
    }
  }
}
```

Formula:

* concurrency = expected RPS per provider
* buffer_size = 1.5 × concurrency

### Initial Pool Size

Configure globally in config.json:

```json theme={null}
{
  "client": {
    "initial_pool_size": 3000
  }
}
```

Formula: initial_pool_size = 1.5 × total expected RPS across all providers

> [!TIP]
>
> See the [Performance Tuning](by-subject/bifrost/providers/bifrost-providers-performance.md) guide for detailed sizing recommendations.

## Tuning Checklist

1. Set container resource limits

Define CPU and memory limits based on expected workload. Start with 2 CPUs / 2GB for moderate loads.

2. Configure GOMEMLIMIT

Set to 90% of container memory limit (e.g., 1800MiB for 2GB container).

3. Tune GOGC

Start with GOGC=200 for throughput; reduce to 100 if memory pressure is high.

4. Set file descriptor limits

Set nofile ulimit to at least 2× your expected concurrent connections.

5. Align Bifrost settings

Match concurrency and buffer_size to your container's CPU count and expected RPS.

6. Monitor and adjust

Watch memory usage, GC pause times, and request latencies. Adjust settings based on observed behavior.

## Troubleshooting

### High Memory Usage

* Reduce GOGC (e.g., from 200 to 100)
* Ensure GOMEMLIMIT is set
* Reduce buffer_size and initial_pool_size

### High Latency Spikes

* May indicate GC pauses; try reducing GOGC
* Check if container is hitting CPU limits
* Verify GOMAXPROCS matches container CPU quota (check startup logs)

### Connection Errors Under Load

* Increase nofile ulimit
* Ensure buffer_size is large enough for traffic spikes
* Check provider rate limits

### Container OOM Killed

* Reduce GOMEMLIMIT to 85% of container memory
* Reduce GOGC to trigger more frequent GC
* Reduce buffer_size and initial_pool_size

## Related Documentation

* [Performance Tuning](by-subject/bifrost/providers/bifrost-providers-performance.md) - Bifrost-specific performance configuration
* [Helm Deployment](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm.md) - Kubernetes deployment with Helm
* [Multi-Node Setup](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-multinode.md) - Scaling across multiple instances
