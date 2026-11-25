---
title: "Reversible Compression (CCR): Retrieving originals (cont. 1)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/ccr.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Reversible Compression (CCR): Retrieving originals (cont. 1)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-ccr.md
  - by-subject/headroom/docs/headroom-docs-content-docs-ccr-2.md
---

# Reversible Compression (CCR)

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/ccr.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Reversible Compression (CCR): Retrieving originals (cont. 1).

## Retrieving originals (cont. 1)

HeadroomClient (the direct SDK integration, no proxy) still routes JSON
tool outputs through SmartCrusher and embeds <<ccr:HASH>> markers when a
compression ratio warrants one, and the original is stored and retrievable
via headroom.cache.compression_store. It does not, however, inject the
headroom_retrieve tool or intercept the model's retrieval call for you --
that wiring lives only in the proxy's request handlers. Resolve markers
yourself with headroom.ccr.marker_resolution.resolve_markers_in_text if
you're integrating CCR outside the proxy.

## Retention

Proxy CCR originals are kept for 1800 seconds (30 minutes) by default. For longer autonomous
agent runs, set HEADROOM_CCR_TTL_SECONDS before starting the proxy:

```bash
HEADROOM_CCR_TTL_SECONDS=7200 headroom proxy
```

Check the effective setting at /v1/retrieve/stats under
store.default_ttl_seconds.

## Message-level CCR

> Retired: The "Message-level CCR via IntelligentContext" feature (where IntelligentContext would store dropped messages in CCR with a retrieval marker) was part of the IntelligentContextConfig API that has since been removed. Context management is now handled automatically by the pipeline without a separate configurable IntelligentContext stage. Tool-output CCR via SmartCrusher and ContentRouter remains fully supported.

## CCR-enabled components

| Component | What it compresses | CCR integration |
|---|---|---|
| SmartCrusher | JSON arrays (tool outputs) | Stores original array, marker includes hash |
| ContentRouter | Code, logs, search results, text | Stores original content by strategy |

## Why CCR matters

| Approach | Risk | Savings |
|---|---|---|
| No compression | None | 0% |
| Traditional compression | Data loss | Depends on content and target ratio |
| CCR compression | None (reversible) | Same range as traditional compression -- CCR changes the risk, not the ratio |

CCR gives you the savings of aggressive compression with zero risk: SmartCrusher, LogCompressor, SearchCompressor, and Kompress can all compress as aggressively as their configuration allows, because the original is always one retrieval away. See [How Compression Works](https://github.com/docs/how-compression-works#content-type-detection) for measured savings ranges per compressor.
