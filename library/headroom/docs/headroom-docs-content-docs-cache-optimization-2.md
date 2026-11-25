---
title: "Cache Optimization: What this means in practice"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/cache-optimization.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@976aa71 (2026-10-10)"
task: "Use Cache Optimization: What this means in practice."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-cache-optimization.md
---

# Cache Optimization

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/cache-optimization.mdx · Verified against: headroom@976aa71 (2026-10-10) · Last reviewed: 2026-11-25 · Task: Use Cache Optimization: What this means in practice.

## What this means in practice

Keep the stable prefix first, keep volatile content out of it, and treat CacheAligner warnings as a signal that the caller needs to move assembly logic.

CacheAligner surfaces prefix instability, provider caches reward byte-identical prefixes, and the caller owns the actual message layout.

Anthropic prefix trackers are retained for at least the resolved provider cache
lifetime plus a 60-second cleanup margin, or the configured session cleanup TTL,
whichever is longer. A configured cache lifetime also applies before the first
confirmed cache write and when a request omits its TTL. Retention is tracked per
conversation lineage: a one-hour session does not extend an unrelated
five-minute session. Expired trackers are discarded before lookup; a later
longer TTL cannot revive their frozen state. Cleanup and recreation retain the
live lineage index, keeping sibling conversations and tool profiles isolated.
Retaining a tracker is not a guarantee that the provider still has its cache.

## Cold-prefix recompaction (when the cache lapses)

Byte-identical forwarding only pays off while the prompt cache is warm. When a
session goes idle past the provider's cache TTL, that cache is dead — so
re-sending the prefix verbatim buys nothing, and it's the one safe moment to
rewrite it. The cold-prefix hook detects a lapsed cache and recompacts the
whole prefix (cross-turn dedupe + superseded-read drop + lossless folds) instead,
then re-caches the smaller result. It only fires on a *confirmed*-cold turn — a
wrong call would bust a warm cache — so it reads the real TTL (exact for Claude
Code via its cache-control env vars; learned over time for other providers).

For models that re-send reasoning as plain text every turn (Kimi/GLM/DeepSeek),
a companion hook Kompresses that reasoning on warm turns and drops it on cold ones.

Both are off by default. See
[Cold-prefix hook & reasoning compaction](https://github.com/docs/configuration#cold-prefix-hook--reasoning-compaction)
for the exact flags and when each is safe to enable.
