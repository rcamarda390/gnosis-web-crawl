---
title: "Benchmarks"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/benchmarks.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Benchmarks."
relates_to: ["headroom-docs-content-docs-benchmarks-2"]
---

# Benchmarks

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/benchmarks.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Benchmarks.

Headroom's core promise: compress context without losing accuracy. This page covers compression benchmarks, accuracy evaluations, and latency overhead. Every number below is measured locally and reproducible (see [Reproducing Results](#reproducing-results)).

For local inference, the main benefit is often faster prompt processing rather than lower API spend. See [Local LLM prefill benchmarking](/docs/local-llm-prefill) for a reproducible passthrough-vs-optimized proxy workflow.

## Compression Performance

Measured on Apple M-series (CPU), Headroom 0.37.0, via `python benchmarks/bench_latency.py` (10 warm iterations per scenario; latency is p50 compression overhead, not an LLM call).

| Content Type | Original | Compressed | Saved | Ratio | Latency (p50) |
|---|---|---|---|---|---|
| JSON array — search results (100 items) | 10,200 | 5,300 | 4,900 | **48%** | 0.20ms |
| JSON array — search results (500 items) | 50,200 | 25,800 | 24,400 | **49%** | 0.77ms |
| Structured logs (100 entries) | 7,600 | 3,600 | 4,000 | **53%** | 0.17ms |
| Structured logs (500 entries) | 35,700 | 16,200 | 19,400 | **54%** | 0.51ms |
| Documentation text (20K tokens) | 20,100 | 1,600 | 18,400 | **92%** | 1.4ms |
| Python source (~200 lines) | 2,600 | 2,600 | 0 | 0.0% | 1.3ms |
| **Total** | **126,400** | **55,100** | **71,300** | **56%** | **4.4ms** |

<Callout type="info" title="Zero compression is intentional">
Python source shows 0% compression: SmartCrusher only compresses JSON arrays, and code passes through to preserve correctness (verified: `headroom/transforms/smart_crusher.py:242`).
</Callout>

## Accuracy Benchmarks

### HTML Extraction

**Dataset**: Scrapinghub Article Extraction Benchmark (181 HTML pages with ground truth), via `allenai/scrapinghub-article-extraction-benchmark` on Hugging Face.

| Metric | Value |
|---|---|
| **F1 Score** | 0.919 |
| **Precision** | 0.875 |
| **Recall** | 0.985 |
| **Compression** | 94.8% |

For LLM applications, recall is critical -- 98.5% means nearly all article content is preserved. The slight precision drop (some extra content) does not hurt LLM accuracy.

### JSON Compression (SmartCrusher)

**Test**: 100-entry JSON log array with one anomalous error entry (error code, resolution, and affected count) injected at position 67, compressed via the public `compress()` API with an OpenAI-format tool-result message.

| Metric | Value |
|---|---|
| Input tokens (before) | 4,937 |
| Input tokens (after) | 3,053 |
| Compression | **38.2%** |
| Error entry preserved in output | Yes (verified by substring check) |

SmartCrusher preserves first N items (schema), last N items (recency), all anomalies (errors, warnings), and statistical distribution. This test confirms the anomalous entry survives compression; it does not include an LLM-graded "correct answers" comparison, which would require a paid API call to reproduce.

### QA Accuracy Preservation

<Callout type="warn" title="Requires a paid LLM call to reproduce">
This comparison (`tests/test_evals/test_html_oss_benchmarks.py::TestQAAccuracyPreservation`) runs SQuAD questions against both the original HTML and the extracted text using an LLM judge, and only executes when `OPENAI_API_KEY` is set. No committed result artifact for it exists in this repo, so no number is published here. Set `OPENAI_API_KEY` and run `pytest tests/test_evals/test_html_oss_benchmarks.py -k qa_accuracy -v -s` to reproduce it yourself.
</Callout>
