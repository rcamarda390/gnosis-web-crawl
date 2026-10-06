---
title: "Run Your Own Benchmarks"
category: benchmarking
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/benchmarking/run-your-own-benchmarks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Run Your Own Benchmarks."
relates_to: ["bifrost-benchmarking-run-your-own-benchmarks-2"]
---

# Run Your Own Benchmarks

> Source: https://docs.getbifrost.ai/benchmarking/run-your-own-benchmarks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Run Your Own Benchmarks.

> Step-by-step guide to benchmark Bifrost in your own environment using the official benchmarking tool.

## Overview

Want to see Bifrost's performance in your specific environment? The [**Bifrost Benchmarking Repository**](https://github.com/maximhq/bifrost-benchmarking) provides everything you need to conduct comprehensive performance tests tailored to your infrastructure and workload requirements.

**What You Can Test:**

* **Custom Instance Sizes** - Test on your preferred AWS/GCP/Azure instances
* **Your Workload Patterns** - Use your actual request/response sizes
* **Different Configurations** - Compare various Bifrost settings
* **Provider Comparisons** - Benchmark against other AI gateways or raw OpenAI
* **Load Scenarios** - Test burst loads, sustained traffic, and endurance

The repo also ships two companion tools:

* **[mocker](https://github.com/maximhq/bifrost-benchmarking/tree/main/mocker)** — a mock LLM provider server with configurable latency, failures, and rate limits. Point your gateways at it to measure pure gateway overhead with zero API costs.
* **[hitter](https://github.com/maximhq/bifrost-benchmarking/tree/main/hitter)** — a load generator for stress-testing a single Bifrost deployment with realistic multi-model/streaming traffic.

> **💡 Open Source**: The benchmarking tool is completely open source! Feel free to submit pull requests if you think anything is missing or could be improved.

***

## Prerequisites

Before running benchmarks, ensure you have:

* **Go 1.24+** installed on your testing machine
* **Bifrost instance** running and accessible
* **Target providers** configured in Bifrost (real providers, or the [mocker](https://github.com/maximhq/bifrost-benchmarking/tree/main/mocker) for cost-free runs)
* **Network access** between benchmark tool and Bifrost
* **Sufficient resources** on the testing machine to generate load

***

## Quick Start

### **1. Clone the Repository**

```bash theme={null}
git clone https://github.com/maximhq/bifrost-benchmarking.git
cd bifrost-benchmarking
```

### **2. Build the Benchmark Tool**

```bash theme={null}
go build benchmark.go
```

This creates a `benchmark` executable (or `benchmark.exe` on Windows).

### **3. Configure Gateway Ports**

Create a `.env` file in the repo root with the port of each gateway you plan to benchmark — the tool reads ports from here, not from flags:

```env theme={null}
BIFROST_PORT=8080
OPENAI_API_KEY=sk-...   # only needed when benchmarking raw OpenAI
```

To compare against other gateways, add their port variables too — the [repo README](https://github.com/maximhq/bifrost-benchmarking#readme) lists every supported gateway and its `.env` variable.

### **4. Run Your First Benchmark**

Either `-rate` (fixed RPS) or `-users` (fixed concurrency) is required:

```bash theme={null}
# Basic benchmark: 500 RPS for 10 seconds
./benchmark -provider bifrost -rate 500

# Custom benchmark: 1000 RPS for 30 seconds
./benchmark -provider bifrost -rate 1000 -duration 30 -output my_results.json
```

> **⚠️ Note**: Omitting `-provider` benchmarks **all** providers sequentially — including `openai`, which sends real requests to `api.openai.com` using your `OPENAI_API_KEY`.

***

## **Basic Configuration**

| Flag | Required | Description | Default |
| - | - | - | - |
| `-rate <number>` | ✅\* | Requests per second (mutually exclusive with `-users`) | None |
| `-users <number>` | ✅\* | Concurrent users to maintain (mutually exclusive with `-rate`) | None |
| `-provider <name>` | ❌ | Gateway to benchmark: `bifrost`, `openai`, or another supported gateway (full list in the [repo README](https://github.com/maximhq/bifrost-benchmarking#readme)); empty runs all | None (all) |
| `-duration <seconds>` | ❌ | Test duration in seconds | `10` |
| `-output <filename>` | ❌ | Results output file | `results.json` |
| `-big-payload` | ❌ | Use a \~10KB request payload instead of the \~200B default | `false` |

\* Exactly one of `-rate` or `-users` must be provided.
