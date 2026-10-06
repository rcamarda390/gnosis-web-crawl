---
title: "Architecture: What Headroom does not rewrite"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/architecture.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Architecture: What Headroom does not rewrite."
relates_to: ["headroom-docs-content-docs-architecture", "headroom-docs-content-docs-architecture-2"]
---

# Architecture

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/architecture.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Architecture: What Headroom does not rewrite.

## What Headroom does not rewrite

- **Your prompt text** — the natural-language instructions you write are preserved. Compression targets bulk content blocks (tool outputs, file reads, logs), not your intent.
- **System prompts** — preserved by default so the hottest part of the prefix cache stays stable. A savings profile can opt into compacting them.
- **Code** — passes through unchanged unless AST-based code compression is explicitly enabled (off by default).
- **Model responses** — returned from the provider unchanged.
- **Short content** — blocks below the minimum-token threshold pass through (overhead would exceed savings).
