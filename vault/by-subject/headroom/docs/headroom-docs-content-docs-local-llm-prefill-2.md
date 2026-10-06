---
title: "Local LLM Prefill Benchmark: Interpreting results"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/local-llm-prefill.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Local LLM Prefill Benchmark: Interpreting results."
relates_to: ["headroom-docs-content-docs-local-llm-prefill"]
---

# Local LLM Prefill Benchmark

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/local-llm-prefill.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Local LLM Prefill Benchmark: Interpreting results.

## Interpreting results

Local inference changes the value proposition:

- Hosted APIs: fewer input tokens usually means lower cost and lower latency.
- Local models: fewer input tokens primarily means less prefill work and lower memory pressure.

Long-running agent sessions tend to show larger gains than short chat turns because repeated file reads, tool outputs, and logs create more compressible context. If a task is mostly short natural-language turns, expect smaller savings.

<Callout type="warning" title="Keep the comparison honest">
Do not compare a cold first run against a warmed second run and attribute all improvement to compression. Keep the server, model, prompt, and agent task stable, and use the dashboard token counts as the primary measurement.
</Callout>
