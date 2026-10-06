---
title: "Reversible Compression (CCR): Why CCR matters"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/ccr.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Reversible Compression (CCR): Why CCR matters."
relates_to: ["headroom-docs-content-docs-ccr", "headroom-docs-content-docs-ccr-2"]
---

# Reversible Compression (CCR)

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/ccr.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Reversible Compression (CCR): Why CCR matters.

## Why CCR matters

| Approach | Risk | Savings |
|---|---|---|
| No compression | None | 0% |
| Traditional compression | Data loss | Depends on content and target ratio |
| CCR compression | None (reversible) | Same range as traditional compression -- CCR changes the risk, not the ratio |

CCR gives you the savings of aggressive compression with zero risk: SmartCrusher, LogCompressor, SearchCompressor, and Kompress can all compress as aggressively as their configuration allows, because the original is always one retrieval away. See [How Compression Works](/docs/how-compression-works#content-type-detection) for measured savings ranges per compressor.
