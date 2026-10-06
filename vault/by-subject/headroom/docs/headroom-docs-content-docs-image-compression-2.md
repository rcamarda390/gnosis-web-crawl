---
title: "Image Compression: Performance"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/image-compression.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Image Compression: Performance."
relates_to: ["headroom-docs-content-docs-image-compression"]
---

# Image Compression

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/image-compression.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Image Compression: Performance.

## Performance

| Metric | Value |
|---|---|
| Image resize | ~5-20ms (measured ~9ms median for a 1024px -> 512px PIL/LANCZOS resize) |
| First request | Model download, cached after (duration depends on network) |
| Router accuracy | 93.7% (fine-tuned MiniLM classifier, 1,157 training examples -- see `headroom/image/trained_router.py`) |
| Model size | ~100MB (PyTorch MiniLM router) or ~32MB (ONNX INT8 router, preferred in production) |
| GPU memory (SigLIP) | ~400MB |

<Callout type="info" title="Automatic with the proxy">
  When using the Headroom proxy, image compression happens automatically on every request that contains images. No code changes needed.
</Callout>
