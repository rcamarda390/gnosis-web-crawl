---
title: "t3.xlarge: Performance Comparison"
category: benchmarking
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/benchmarking/t3.xl.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use t3.xlarge: Performance Comparison."
relates_to: ["bifrost-benchmarking-t3-xl"]
---

# t3.xlarge

> Source: https://docs.getbifrost.ai/benchmarking/t3.xl.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use t3.xlarge: Performance Comparison.

## Performance Comparison

### **vs. t3.medium Performance**

| Metric | t3.medium | t3.xlarge | Improvement |
| - | - | - | - |
| **Bifrost Overhead** | 59 µs | 11 µs | **-81%** |
| **Average Latency** | 2.12s | 1.61s | **-24%** |
| **Queue Wait Time** | 47.13 µs | 1.67 µs | **-96%** |
| **JSON Marshaling** | 63.47 µs | 26.80 µs | **-58%** |
| **Response Parsing** | 11.30 ms | 2.11 ms | **-81%** |
| **Response Size Handled** | 1.37 KB | 10.32 KB | **+7.5x** |
| **Peak Memory Usage** | 1,312.79 MB | 3,340.44 MB | +155% |
| **Memory Utilization** | 33% | 21% | **-36%** |

**Key Insights:**

* **81% overhead reduction** while handling 7.5x larger responses
* **Exceptional efficiency** with only 21% memory utilization
* **Dramatic queue performance** improvements
* **Substantial headroom** for growth and traffic spikes

***

## Next Steps

* **[Run Your Own Benchmarks](./run-your-own-benchmarks)** with your specific payload sizes
* **[Compare with t3.medium](./t3.medium)** for cost-optimization analysis

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
