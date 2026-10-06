---
title: "Cache Optimization: Cold-prefix recompaction (when the cache lapses)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/cache-optimization.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Cache Optimization: Cold-prefix recompaction (when the cache lapses)."
relates_to: ["headroom-docs-content-docs-cache-optimization"]
---

# Cache Optimization

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/cache-optimization.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Cache Optimization: Cold-prefix recompaction (when the cache lapses).

## Cold-prefix recompaction (when the cache lapses)

Byte-identical forwarding only pays off while the prompt cache is warm. When a
session goes idle past the provider's cache TTL, that cache is dead — so
re-sending the prefix verbatim buys nothing, and it's the one safe moment to
rewrite it. The **cold-prefix hook** detects a lapsed cache and recompacts the
whole prefix (cross-turn dedupe + superseded-read drop + lossless folds) instead,
then re-caches the smaller result. It only fires on a *confirmed*-cold turn — a
wrong call would bust a warm cache — so it reads the real TTL (exact for Claude
Code via its cache-control env vars; learned over time for other providers).

For models that re-send **reasoning** as plain text every turn (Kimi/GLM/DeepSeek),
a companion hook Kompresses that reasoning on warm turns and drops it on cold ones.

Both are off by default. See
[Cold-prefix hook & reasoning compaction](/docs/configuration#cold-prefix-hook--reasoning-compaction)
for the exact flags and when each is safe to enable.
