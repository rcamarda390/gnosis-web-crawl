---
title: "Run Your Own Benchmarks: **Advanced Configuration**"
category: benchmarking
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/benchmarking/run-your-own-benchmarks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Run Your Own Benchmarks: **Advanced Configuration**."
relates_to: ["bifrost-benchmarking-run-your-own-benchmarks", "bifrost-benchmarking-run-your-own-benchmarks-3"]
---

# Run Your Own Benchmarks

> Source: https://docs.getbifrost.ai/benchmarking/run-your-own-benchmarks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Run Your Own Benchmarks: **Advanced Configuration**.

## **Advanced Configuration**

| Flag | Description | Default |
| - | - | - |
| `-timeout <seconds>` | Request timeout — set to duration + expected backend latency | `300` |
| `-cooldown <seconds>` | Cooldown between provider tests | `60` |
| `-model <name>` | Model to put in the request payload | `gpt-4o-mini` |
| `-host <address>` | Host address of the gateway servers | `localhost` |
| `-path <path>` | API path to hit (e.g. `chat/completions`, `embeddings`) | `chat/completions` |
| `-suffix <suffix>` | URL route suffix prepended to the path | `v1` |
| `-request-type <type>` | `chat` or `embedding` — controls payload shape | `chat` |
| `-prompt-file <path>` | File whose content is used as the prompt (for large-prompt tests) | `""` |
| `-ramp-up` | Gradually ramp users up (only with `-users`) | `false` |
| `-ramp-up-duration <seconds>` | Seconds to ramp from 1 to `-users` users | `0` |
| `-debug` | Detailed logging and periodic status updates | `false` |

## **Rate vs. Users Mode**

* **`-rate`** sends requests at a constant RPS regardless of response times — best for measuring throughput capacity and latency under a known load.
* **`-users`** keeps exactly N requests in flight at all times; as one completes, the next is dispatched. Throughput becomes ≈ `users / avg_latency` — best for simulating connection pools and realistic client behavior.

***

## Benchmark Scenarios

### **1. Basic Performance Test**

Test standard performance with typical request sizes:

```bash theme={null}
./benchmark -provider bifrost -rate 1000 -duration 60 -output basic_test.json
```

**Use Case**: General performance validation

### **2. High-Load Stress Test**

Push your instance to its limits:

```bash theme={null}
./benchmark -provider bifrost -rate 5000 -duration 120 -output stress_test.json
```

**Use Case**: Capacity planning and SLA validation

### **3. Large Payload Test**

Test with bigger request/response sizes:

```bash theme={null}
./benchmark -provider bifrost -rate 500 -duration 60 -big-payload -output large_payload.json
```

**Use Case**: Document processing, code generation workloads

### **4. Endurance Test**

Long-running stability test:

```bash theme={null}
./benchmark -provider bifrost -rate 1000 -duration 1800 -timeout 2100 -output endurance_test.json
```

**Use Case**: Production readiness validation (30-minute test)

### **5. Concurrent Users with Ramp-Up**

Simulate realistic traffic that gradually builds:

```bash theme={null}
./benchmark -provider bifrost -users 500 -duration 600 -ramp-up -ramp-up-duration 120 -output rampup_test.json
```

**Use Case**: Realistic user behavior — ramps from 1 to 500 concurrent users over 2 minutes, then holds

### **6. Comparative Benchmarking**

Compare Bifrost against other gateways (each gateway's port comes from `.env`):

```bash theme={null}
# Test Bifrost
./benchmark -provider bifrost -rate 1000 -duration 60 -output bifrost_results.json

# Test another gateway (its port configured in .env — supported gateways listed in the repo README)
./benchmark -provider <gateway> -rate 1000 -duration 60 -output gateway_results.json

# Test direct OpenAI (needs OPENAI_API_KEY in .env; note the explicit path)
./benchmark -provider openai -path v1/chat/completions -rate 100 -duration 60 -output openai_results.json
```

***
