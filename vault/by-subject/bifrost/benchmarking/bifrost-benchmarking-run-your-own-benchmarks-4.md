---
title: "Run Your Own Benchmarks: Troubleshooting"
category: benchmarking
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/benchmarking/run-your-own-benchmarks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Run Your Own Benchmarks: Troubleshooting."
relates_to: ["bifrost-benchmarking-run-your-own-benchmarks", "bifrost-benchmarking-run-your-own-benchmarks-3"]
---

# Run Your Own Benchmarks

> Source: https://docs.getbifrost.ai/benchmarking/run-your-own-benchmarks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Run Your Own Benchmarks: Troubleshooting.

## Troubleshooting

### **Common Issues**

**"Either --rate or --users flag must be provided":**

* Exactly one of `-rate` or `-users` is required; they are mutually exclusive.

**Connection Refused:**

```bash theme={null}
# Check if Bifrost is running
curl http://localhost:8080/health

# Verify port configuration
netstat -an | grep 8080
```

* Check the provider's port (e.g. `BIFROST_PORT`) is defined in the `.env` file at the repo root.

**"No process found on port":**

* The gateway isn't running, or the `.env` port is wrong. The benchmark still runs; only memory stats are skipped.

**"Attack for \[Provider] timed out":**

* Raise `-timeout`; it must cover `duration + backend latency`.

**High Error Rates:**

* Check provider API key limits
* Verify Bifrost configuration
* Monitor upstream provider status
* Reduce request rate for baseline test

**Inconsistent Results:**

* Run multiple test iterations
* Account for network variability
* Use longer test durations (60+ seconds)
* Isolate testing environment
* Point the gateway at the repo's [mock provider](https://github.com/maximhq/bifrost-benchmarking/tree/main/mocker) to eliminate upstream variability

***

## Next Steps

### **After Running Benchmarks**

1. **Analyze Results**: Compare against [official benchmarks](./getting-started)
2. **Optimize Configuration**: Tune based on your specific results
3. **Plan Capacity**: Size instances based on measured performance
4. **Set Up Monitoring**: Track key metrics in production

### **Compare Results**

* **[t3.medium Performance](./t3.medium)** - Compare against medium instance results
* **[t3.xlarge Performance](./t3.xl)** - Compare against high-performance configuration

**Ready to benchmark? Clone the [repository](https://github.com/maximhq/bifrost-benchmarking) and start testing!**

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
