---
title: "Run Your Own Benchmarks: Understanding Results"
category: benchmarking
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/benchmarking/run-your-own-benchmarks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Run Your Own Benchmarks: Understanding Results."
relates_to: ["bifrost-benchmarking-run-your-own-benchmarks", "bifrost-benchmarking-run-your-own-benchmarks-2", "bifrost-benchmarking-run-your-own-benchmarks-4"]
---

# Run Your Own Benchmarks

> Source: https://docs.getbifrost.ai/benchmarking/run-your-own-benchmarks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Run Your Own Benchmarks: Understanding Results.

## Understanding Results

The benchmark tool writes per-provider metrics to the output file (keyed by provider, latest run per provider):

### **Key Metrics Explained**

```json theme={null}
{
  "bifrost": {
    "requests": 30000,
    "rate": 500.12,
    "success_rate": 99.8,
    "mean_latency_ms": 45.2,
    "p50_latency_ms": 42.1,
    "p99_latency_ms": 156.7,
    "max_latency_ms": 203.4,
    "throughput_rps": 498.5,
    "timestamp": "2025-01-14T10:30:00Z",
    "status_code_counts": {
      "200": 29940,
      "500": 60
    },
    "server_peak_memory_mb": 256.7,
    "server_avg_memory_mb": 189.3,
    "drop_reasons": {
      "HTTP 500": 60
    }
  }
}
```

### **Critical Performance Indicators**

**Success Rate:**

* **Target**: >99.9% for production readiness
* **Excellent**: 100% (perfect reliability)

**Latency Metrics:**

* **P50 (Median)**: Typical user experience
* **P99**: Worst-case user experience
* **Mean**: Overall average performance

**Memory Usage:**

* **Peak / Average**: server-side RSS sampled during the run — the tool finds the gateway process by its configured port, so run the benchmark on the same machine as the gateway to capture memory stats

**Drop Reasons:**

* Categorized failure analysis (timeouts, HTTP errors, connection failures)

***

## Instance Sizing Recommendations

Based on your benchmark results, use these guidelines for production sizing:

### **Resource Planning Matrix**

| Target RPS | Memory Usage | Recommended Instance | Notes |
| - | - | - | - |
| **\< 1,000** | \< 1GB | t3.small | Cost-effective for light loads |
| **1,000 - 3,000** | 1-2GB | t3.medium | Balanced performance/cost |
| **3,000 - 5,000** | 2-4GB | t3.large | High-performance production |
| **5,000+** | 3-6GB | t3.xlarge+ | Enterprise/mission-critical |

### **Configuration Tuning Based on Results**

**If seeing high latency:**

* Increase `initial_pool_size`
* Increase `buffer_size`
* Consider larger instance

**If memory usage is high:**

* Decrease `initial_pool_size`
* Optimize `buffer_size`
* Monitor for memory leaks

**If success rate \< 100%:**

* Reduce request rate
* Increase timeout settings
* Check provider limits

***

## Advanced Testing Scenarios

### **Burst Load Testing**

Simulate traffic spikes:

```bash theme={null}
# Normal load
./benchmark -provider bifrost -rate 1000 -duration 300 -output normal_load.json

# Burst load (simulate 5x spike)
./benchmark -provider bifrost -rate 5000 -duration 60 -output burst_load.json
```

### **Multi-Instance Testing**

Test horizontal scaling — environment variables override `.env`, so you can target multiple instances in parallel:

```bash theme={null}
# Instance 1
BIFROST_PORT=8080 ./benchmark -provider bifrost -rate 2500 -duration 120 -output instance_1.json &

# Instance 2
BIFROST_PORT=8081 ./benchmark -provider bifrost -rate 2500 -duration 120 -output instance_2.json &

# Wait for both to complete
wait
```

### **Embeddings Benchmarking**

Benchmark embeddings endpoints, optionally with very large prompts from a file:

```bash theme={null}
./benchmark -provider bifrost -request-type embedding -path embeddings \
  -model text-embedding-3-small -prompt-file 10kbprompt.txt -rate 10 -duration 30
```

The repo root includes `10kbprompt.txt` and `50kbprompt.txt` as ready-made fixtures.

***

## Continuous Benchmarking

### **Automated Testing Pipeline**

Set up regular performance regression testing:

```bash theme={null}
#!/bin/bash
# daily_benchmark.sh

DATE=$(date +%Y%m%d_%H%M%S)
OUTPUT_DIR="benchmarks/$DATE"
mkdir -p $OUTPUT_DIR

# Run standard benchmarks
./benchmark -provider bifrost -rate 1000 -duration 300 -output "$OUTPUT_DIR/standard.json"
./benchmark -provider bifrost -rate 3000 -duration 180 -output "$OUTPUT_DIR/high_load.json"
./benchmark -provider bifrost -rate 500 -duration 600 -big-payload -output "$OUTPUT_DIR/large_payload.json"

echo "Benchmarks completed: $OUTPUT_DIR"
```

### **Performance Monitoring Integration**

Monitor key metrics over time:

* **Success rate trends**
* **Latency percentile changes**
* **Memory usage patterns**
* **Throughput capacity**

***
