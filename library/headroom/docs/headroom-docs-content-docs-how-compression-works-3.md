---
title: "How Compression Works: What Happens Under the Hood"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/how-compression-works.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use How Compression Works: What Happens Under the Hood."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-how-compression-works.md
  - by-subject/headroom/docs/headroom-docs-content-docs-how-compression-works-2.md
---

# How Compression Works

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/how-compression-works.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use How Compression Works: What Happens Under the Hood.

## What Happens Under the Hood

When you call compress(), here is the full sequence:

1. Safety gates -- protected tools, recent turns, frozen cache prefixes, and minimum-size rules decide what may change.
2. Content detection -- Magika when available plus deterministic pattern matching identifies the content type.
3. Structural compression -- format-specific handlers compact JSON, logs, search results, tables, configuration, HTML, and other recognized structures.
4. Fallback compression -- Kompress handles eligible text when its runtime is available; a no-saving or failed transform passes the original through.
5. CCR storage in proxy flows -- when CCR is enabled, originals for marker-bearing compression are retained for later retrieval. --lossless and --no-ccr intentionally use different contracts; see [Reversible Compression](https://github.com/docs/ccr).

Zero-config by default

  The pipeline works out of the box with no configuration. All detection, routing, and compression happens automatically. Configuration is available when you need fine-grained control.
