---
title: "Benchmarks: Methodology notes"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/benchmarks.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Benchmarks: Methodology notes."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-benchmarks.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-benchmarks-2.md
---

# Benchmarks

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/benchmarks.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Benchmarks: Methodology notes.

## Methodology notes

- Each bench runs once per release and the median of ≥3 runs is recorded.
- Synthetic corpora are deterministic — seeded generators, repeatable.
- Eval cases are human-authored and cover guides, architecture docs, and git-history paths.
- Benchmarks run on laptop CPU — datacentre numbers will be higher but the shape is stable.
- These are ceilings, not guarantees. Production sees extra cost from concurrent
  clients, larger chunks, and network transport for HTTP or PostgreSQL.
