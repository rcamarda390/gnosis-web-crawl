---
title: "Benchmarks: SDK Compression Latency"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/benchmarks.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Benchmarks: SDK Compression Latency."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-benchmarks.md
---

# Benchmarks

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/benchmarks.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use Benchmarks: SDK Compression Latency.

## SDK Compression Latency

Measured per-scenario on Apple M-series (CPU) via python benchmarks/bench_latency.py --scenario json --iterations 10. This is the local compression pipeline's own overhead — no LLM call is involved.

| Scenario | Tokens In | Tokens Out | Saved | p50 (ms) | p95 (ms) |
|----------|-----------|------------|-------|----------|----------|
| JSON: Search Results (100 items) | 10.2K | 5.3K | 4.9K | 0.20 | 0.21 |
| JSON: Search Results (500 items) | 50.2K | 25.8K | 24.4K | 0.77 | 1.1 |
| JSON: Search Results (1K items) | 100.5K | 51.7K | 48.8K | 1.4 | 1.6 |
| JSON: API Responses (500 items) | 38.9K | 21.8K | 17.0K | 0.77 | 0.80 |
| JSON: Database Rows (1K rows) | 43.7K | 16.2K | 27.5K | 0.78 | 0.81 |
| JSON: String Array (100 strings) | 1.1K | 226 | 825 | 0.15 | 0.16 |
| JSON: String Array (500 strings) | 4.9K | 228 | 4.6K | 0.11 | 0.12 |
| JSON: Number Array (200 numbers) | 1.2K | 146 | 1.1K | 0.17 | 0.18 |
| JSON: Mixed Array (250 items) | 2.3K | 1.1K | 1.2K | 0.24 | 0.25 |

## Cost-Benefit Analysis

Net latency benefit = LLM time saved from fewer tokens minus compression overhead (at Claude Sonnet 4.5's 0.03ms/token prefill rate, $3.0/MTok input pricing):

| Scenario | Compress (ms) | LLM Saved (ms) | Net Benefit | Savings per 1K Requests |
|----------|---------------|-----------------|-------------|------------------------|
| JSON: Search Results (100 items) | 0.20 | 146 | +145.8ms | $14.60 |
| JSON: Search Results (500 items) | 0.77 | 731 | +730.2ms | $73.09 |
| JSON: Search Results (1K items) | 1.4 | 1,464 | +1,462.6ms | $146.40 |
| JSON: API Responses (500 items) | 0.77 | 511 | +510.2ms | $51.10 |
| JSON: Database Rows (1K rows) | 0.78 | 824 | +822.9ms | $82.36 |

Compression paid for itself in latency for all 25 compressing scenarios measured (JSON, structured logs, agentic multi-turn, and long-document text) against Claude Sonnet 4.5. Slower and more expensive models (Opus) benefit even more, since the same compression overhead offsets a larger per-token prefill cost.

## Pipeline Step Timing

Measured via the same bench_latency.py run's per-transform breakdown (content detection + routing is the dominant step in every JSON scenario):

| Scenario | content_router p50 | % of total pipeline time |
|---|---|---|
| JSON: String Array (500 strings) | 0.08ms | 68% |
| JSON: Search Results (100 items) | 0.16ms | 82% |
| JSON: Mixed Array (250 items) | 0.21ms | 85% |
| JSON: Database Rows (1K rows) | 0.72ms | 95% |
| JSON: Search Results (5K items) | 6.6ms | 99% |

ContentRouter accounted for 68--99% of pipeline cost across the 14 JSON scenarios measured (mean ~87%), the rest going to tokenization and the compression transform itself.

## Reproducing Results

```bash
git clone https://github.com/headroomlabs-ai/headroom.git
cd headroom
pip install -e ".[evals,html]"
pytest tests/test_evals/ -v -s

# Latency and compression-ratio tables above
python benchmarks/bench_latency.py
```
