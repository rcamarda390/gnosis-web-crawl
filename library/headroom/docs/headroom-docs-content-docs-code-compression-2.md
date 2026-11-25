---
title: "Code Compression: Before and After"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/code-compression.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Code Compression: Before and After."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-code-compression.md
---

# Code Compression

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/code-compression.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Code Compression: Before and After.

## Before and After

```python
# Before (full source file)
def process_data(items: List[str]) -> Dict[str, int]:
    """Process items and count occurrences."""
    result = {}
    for item in items:
        item = item.strip().lower()
        if item in result:
            result[item] += 1
        else:
            result[item] = 1
    return result

# After (signature preserved, body compressed)
def process_data(items: List[str]) -> Dict[str, int]:
    """Process items and count occurrences."""
    result = {}
    for item in items:
    # ... (5 lines compressed)
    pass
```

The LLM sees the function's purpose, its input/output types, and the general approach -- enough to reason about the code without needing every implementation line.

## Installation

```bash
# Install tree-sitter language pack
pip install "headroom-ai[code]"
```

## Memory Management

Tree-sitter parsers are lazy-loaded and cached. You can free memory when done:

```python
from headroom.transforms import is_tree_sitter_available
from headroom.transforms.code_compressor import unload_tree_sitter

# Check if tree-sitter is installed
print(is_tree_sitter_available())  # True

# Free memory when done
unload_tree_sitter()
```

## Performance

| Metric | Value |
|---|---|
| Compression | 40-70% token reduction |
| Speed | ~10-50ms per file |
| Memory | ~50MB (tree-sitter parsers) |
| Syntax validity | Guaranteed |

Routing differs between the proxy and the library API

  ContentRouter always *detects* source code automatically, but whether it routes that code to CodeAwareCompressor depends on the entry point. headroom proxy enables code-aware routing by default (HEADROOM_CODE_AWARE_ENABLED defaults to on; disable with --no-code-aware or HEADROOM_CODE_AWARE_ENABLED=0). The one-function compress() API and HeadroomClient, however, build ContentRouterConfig with its own default, enable_code_aware=False -- there, detected code is left unchanged (it is never handed to the prose model, Kompress, which drops keywords) unless you construct your own pipeline with ContentRouterConfig(enable_code_aware=True). Direct usage of CodeAwareCompressor, as shown on this page, is unaffected either way. See [How Compression Works](https://github.com/docs/how-compression-works#content-type-detection).
