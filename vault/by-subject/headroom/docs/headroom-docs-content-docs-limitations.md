---
title: "Limitations"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/limitations.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Limitations."
relates_to: ["headroom-docs-content-docs-limitations-2"]
---

# Limitations

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/limitations.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Limitations.

Headroom is designed to compress LLM context without losing accuracy. This page documents when it helps, when it does not, and the safety gates that prevent harmful compression.

## When Headroom Helps vs. Does Not

<Callout type="info" title="Methodology">
  The compression figures below are not from a published, repeatable
  benchmark suite -- we could not trace a prior version of this table to one.
  Instead of an unsourced number, each row is a directional single-sample
  measurement taken with `compress()` against a synthetic payload of that
  shape. For a seeded, committed harness that reproduces figures of this kind
  exactly, run `uv run python benchmarks/index_proof_table.py --seed 20260902`.
  Your own traffic will
  vary; measure it with `client.chat.completions.simulate()` (see
  [Troubleshooting](/docs/troubleshooting#use-simulation-to-inspect-transforms))
  rather than treating these as guarantees.
</Callout>

| Content Type | Compression (single-sample) | Latency Impact | Best For |
|---|---|---|---|
| **JSON: Arrays of dicts** (search results, API responses, DB rows) | ~52% (200-item sample) | Net latency win on Sonnet/Opus | Primary use case |
| **JSON: Arrays of strings** (file paths, log lines, tags) | ~95% (300-item sample) | Net latency win | String dedup + sampling |
| **JSON: Arrays of numbers** (metrics, time series) | ~97% (500-item sample) | Net latency win | Statistical summary |
| **JSON: Mixed-type arrays** | ~45% (200-item sample) | Net latency win | Group-by-type compression |
| **Structured logs** (as JSON) | Varies widely with duplication -- see methodology note | Net latency win | Log entries in tool outputs |
| **Agentic conversations** (multi-turn) | Not independently measured for this page | Break-even to net win | Multi-tool agent sessions |
| **Plain text** (documentation, articles) | Requires the optional `kompress`/ML text path; not exercised in this measurement pass | Adds latency (cost savings only) | Cost optimization |
| **Code** | Passthrough | Minimal overhead | See below |
| **RAG document contexts** | Passthrough | Minimal overhead | Not compressed |

## Where Headroom Adds the Most Value

- Long agent sessions with accumulated tool outputs
- JSON-heavy workflows -- API responses, database queries
- Build and test output
- Multi-tool agents (repeated tool results compound the per-call savings above)

## Where Headroom Adds Little Value

- Short conversational exchanges -- overhead can exceed savings on small payloads
- Code-only sessions (reading/writing files) -- code passes through
- Single-turn requests with no accumulated context

## What Headroom Does NOT Compress

- **Short messages** (below `min_tokens_to_compress`, 50 tokens by default -- `headroom/transforms/content_router.py:4806`) -- overhead exceeds savings
- **Source code** -- passes through unchanged to preserve correctness
- **grep/search results** -- compact structured format, already minimal
- **Images** -- counted at fixed token cost (~1,600 tokens), not compressed
- **System prompts** -- preserved for prefix cache compatibility
