---
title: "Text & Log Compression: Performance"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/text-and-logs.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Text & Log Compression: Performance."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-text-and-logs.md
  - by-subject/headroom/docs/headroom-docs-content-docs-text-and-logs-2.md
---

# Text & Log Compression

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/text-and-logs.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Text & Log Compression: Performance.

## Performance

Speed depends heavily on input size and shape; the figures below are one
measurement each (warm process, this package version), not a guarantee:

| Compressor | Measured Input | Measured Output | Measured Speed (warm) |
|---|---|---|---|
| SearchCompressor | 1,000 matches across 60 files | 30 matches | ~2.0ms |
| LogCompressor | 5,000 lines, ~12 errors | 67 lines | ~17ms |
| DiffCompressor | 30-file / 90-hunk synthetic diff | changed hunks only | ~0.4ms |
| TextCrusher | 10,000 chars of prose | ~50% of input tokens (target_ratio default) | ~0.7ms |
| KompressCompressor | Plain text | Highly variable (see the ranges above) | model-dependent; first call after process start pays a one-time model-load cost |
