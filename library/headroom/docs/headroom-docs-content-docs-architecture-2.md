---
title: "Architecture: ContentRouter"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/architecture.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Architecture: ContentRouter."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-architecture.md
  - by-subject/headroom/docs/headroom-docs-content-docs-architecture-3.md
---

# Architecture

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/architecture.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Architecture: ContentRouter.

## ContentRouter

ContentRouter detects the type of each content block and dispatches it to exactly one compressor:

| Detected content | Compressor | Typical savings |
|---|---|---|
| JSON arrays (tool outputs) | SmartCrusher | 70–90% |
| Source code | CodeAwareCompressor (opt-in; off by default) | 40–70% |
| Search / grep results | SearchCompressor | 80–95% |
| Build / test logs | LogCompressor | 85–95% |
| Diffs | DiffCompressor | 40–80% |
| HTML | HTMLExtractor (trafilatura) | 70–90% |
| Tabular (CSV/TSV/markdown tables) | TabularCompressor | 60–90% |
| Structured config (YAML/TOML/INI) | ConfigCompressor | 40–70% |
| Plain text | TextCrusher | 30–60% |
| Anything else | Kompress (ML fallback) | varies |

To avoid recompressing the same content, ContentRouter keeps a two-tier, TTL-bounded cache: a *skip set* of content already known not to compress, and a *result cache* of previously compressed output. Default TTL is 30 minutes.

## Rust core

The heaviest compressors run in a native Rust extension — headroom._core, built with PyO3 — that the proxy loads at startup. SmartCrusher and the search/log/diff compressors and content detection are Rust-backed; the Python classes you import are thin, API-compatible shims over them. The ML fallback (Kompress, a ModernBERT token compressor) runs separately through ONNX Runtime, either locally or offloaded to a remote endpoint (see [Text & Logs](https://github.com/docs/text-and-logs)).

## Compression modes and provider caches

Headroom runs in one of two modes (--mode, default cache):

- cache mode (default) — compresses only the newest delta in each turn and forwards prior turns byte-faithfully, so the provider's prefix cache is never invalidated mid-conversation. Best for coding agents and any long, multi-turn session.
- token mode — prioritizes raw token removal and may recompress earlier turns, trading some cache stability for maximum savings.

Because prefix caching is where most of the cost savings live on multi-turn workloads, keeping the stable prefix intact matters. What each provider's cache buys you:

| Provider | Mechanism | Savings on cached tokens |
|----------|-----------|--------------------------|
| Anthropic | cache_control on the stable prefix | up to ~90% |
| OpenAI | automatic prefix caching | up to ~50% |
| Google | CachedContent API | up to ~75% |

See [Cache Optimization](https://github.com/docs/cache-optimization) and [Savings Profiles](https://github.com/docs/proxy#savings-profiles) for how the two modes interact with the built-in profiles.

## CCR: Compress-Cache-Retrieve

Compression is reversible. When ContentRouter compresses a tool output, the original is stored in a local Compress-Cache-Retrieve (CCR) store. If the model needs the full data, it calls a headroom_retrieve tool and gets the original back.

```
Compress:  1000 items  ->  15 items   (original stored in CCR)
Cache:     hash-indexed local SQLite store
Retrieve:  model calls headroom_retrieve("abc123")  ->  original 1000 items
```

CCR is on by default. Disable the markers and the injected retrieval tool with --no-ccr, or run a marker-free, format-native lossless mode with --lossless. See [Reversible Compression (CCR)](https://github.com/docs/ccr).

## TOIN: Tool Output Intelligence Network

TOIN learns which fields matter for a given tool over repeated calls — which items get retrieved, which fields carry signal — and feeds that back into SmartCrusher's importance scoring so compression gets sharper for the tools you actually use.

TOIN is local and observation-only: it aggregates statistics on your own machine (or your own proxy instance). The learned patterns stay on your machine and are not shared across users. When the anonymous session beacon is on (the default; see [Security model](https://github.com/docs/security-model#the-beacon-is-on-by-default)), a content-free structural descriptor of each tool output (bucketed field count, nesting depth, shape flags) and token counts are included in it; the same switches turn that off. For a brand-new tool type it falls back to statistical heuristics and improves as it observes more calls.
