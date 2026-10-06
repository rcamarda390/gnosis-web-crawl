---
title: "Text & Log Compression: TextCrusher"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/text-and-logs.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Text & Log Compression: TextCrusher."
relates_to: ["headroom-docs-content-docs-text-and-logs"]
---

# Text & Log Compression

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/text-and-logs.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Text & Log Compression: TextCrusher.

## TextCrusher

Extractive prose compression -- it keeps the most relevant input sentences verbatim (selection, not rewriting). Best for documentation, README files, and prose content. `TextCrusher` lives in its own module rather than the `headroom.transforms` package root:

```python
from headroom.transforms.text_crusher import TextCrusher

long_text = """
... thousands of lines of documentation ...
"""

compressor = TextCrusher()
result = compressor.compress(long_text, context="authentication")

print(result.compressed)
print(f"{result.original_tokens} -> {result.compressed_tokens} tokens")
```

**What gets preserved:**
- Paragraphs relevant to the context query
- Headers and section markers
- Document structure and organization

## Kompress

```python
from headroom.transforms.kompress_compressor import KompressCompressor

compressor = KompressCompressor()
result = compressor.compress(long_output)

print(f"Before: {result.original_tokens} tokens")
print(f"After: {result.compressed_tokens} tokens")
print(f"Saved: {result.savings_percentage:.1f}%")
```

<Callout type="info" title="LLMLingua was removed">
  The old LLMLingua transform and helper functions are no longer exported. Use Kompress and ContentRouter for text compression.
</Callout>

## Content Type Detection

If you're building your own routing logic, you can use the content type detector directly:

```python
from headroom.transforms import detect_content_type, ContentType, SearchCompressor, LogCompressor

# A single file:line:content line isn't enough signal -- the detector wants
# several matching lines before it calls something SEARCH_RESULTS.
content = "src/main.py:42:def process():\nsrc/utils.py:10:def helper():\nsrc/models.py:5:class Foo:"

detection = detect_content_type(content)
if detection.content_type == ContentType.SEARCH_RESULTS:
    result = SearchCompressor().compress(content, context="process")
elif detection.content_type == ContentType.BUILD_OUTPUT:
    result = LogCompressor().compress(content)
elif detection.content_type == ContentType.PLAIN_TEXT:
    from headroom.transforms.text_crusher import TextCrusher
    result = TextCrusher().compress(content, context="process")
```

## When Each Compressor Is Used

The ContentRouter selects the right compressor automatically. Here's when each fires:

| Content Pattern | Compressor | Detection Signal |
|---|---|---|
| `file:line:content` lines | SearchCompressor | grep/ripgrep output format |
| `file-line-content` context lines (`grep -A/-B/-C`) | SearchCompressor | grep/ripgrep context-line format (same section carving as match lines; `file:line:content` and context lines may mix with `--` separators) |
| pytest, npm, cargo markers | LogCompressor | Build tool output patterns |
| `---/+++` and `@@` markers | DiffCompressor | Unified diff format |
| Prose, documentation | KompressCompressor | ContentRouter's default for `PLAIN_TEXT` (`CompressionStrategy.TEXT` and `KOMPRESS` share the same ML compressor dispatch -- see `headroom/transforms/content_router.py:3524-3540`) |
| Long plain text that exceeds Kompress's size gate | TextCrusher | Request-path-safe fallback when the content is too large for synchronous ONNX inference (`_kompress_max_tokens`); TextCrusher is not ContentRouter's default path for ordinary prose |

## Performance

Speed depends heavily on input size and shape; the figures below are one
measurement each (warm process, this package version), not a guarantee:

| Compressor | Measured Input | Measured Output | Measured Speed (warm) |
|---|---|---|---|
| SearchCompressor | 1,000 matches across 60 files | 30 matches | ~2.0ms |
| LogCompressor | 5,000 lines, ~12 errors | 67 lines | ~17ms |
| DiffCompressor | 30-file / 90-hunk synthetic diff | changed hunks only | ~0.4ms |
| TextCrusher | 10,000 chars of prose | ~50% of input tokens (`target_ratio` default) | ~0.7ms |
| KompressCompressor | Plain text | Highly variable (see the ranges above) | model-dependent; first call after process start pays a one-time model-load cost |
