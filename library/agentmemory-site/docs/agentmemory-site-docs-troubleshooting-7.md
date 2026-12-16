---
title: "Troubleshooting: Metrics"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/troubleshooting.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Troubleshooting: Metrics."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting-6.md
---

# Troubleshooting

> Source: https://www.agent-memory.dev/docs/troubleshooting.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Troubleshooting: Metrics.

## Metrics

The worker records named OpenTelemetry counters and histograms (observations.total, search.total, search.latency\_ms, compression.success/failure, embedding.latency\_ms, circuit\_breaker.open, and more) through the iii-engine's meter, so they flow to wherever the engine's OTel exporter points. Without an exporter they cost nothing (no-op). GET /health also returns per-function call counts and latencies under functionMetrics, which the viewer renders — the quickest way to see what your agents are actually calling.
Agent-specific failure modes (Codex Desktop silent hooks, OpenClaw slot claims, Antigravity path rules) live on each [integration page](by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md).
