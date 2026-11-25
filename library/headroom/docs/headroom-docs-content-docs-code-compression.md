---
title: "Code Compression"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/code-compression.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Code Compression."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-code-compression-2.md
---

# Code Compression

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/code-compression.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Code Compression.

Headroom's CodeAwareCompressor uses tree-sitter to parse source code into an AST, then selectively compresses function bodies while preserving the structural elements that LLMs need -- imports, signatures, type annotations, and error handlers.

## Why AST-Aware Compression?

Naive truncation breaks code. Cutting a function in half leaves invalid syntax that confuses the LLM. CodeAwareCompressor guarantees:

- Syntax validity -- output always parses correctly
- Structural preservation -- imports, signatures, types, decorators are kept intact
- Lightweight -- ~50MB of tree-sitter parsers, loaded lazily and cached

## Supported Languages

| Tier | Languages | Support Level |
|---|---|---|
| Tier 1 | Python, JavaScript, TypeScript | Full AST analysis |
| Tier 2 | Go, Rust, Java, C, C++, C#, PHP | Function body compression |

## What Gets Preserved vs Compressed

Always preserved:
- Import statements
- Function and method signatures
- Class definitions
- Type annotations
- Decorators

Compressed:
- Function bodies (implementations)
- Comments (unless configured to preserve)
- Verbose docstrings (configurable: full, first line, or removed)

## Example

```python
from headroom.transforms import CodeAwareCompressor, CodeCompressorConfig

# min_tokens_for_compression defaults to 100; a snippet this small needs an
# explicit override or it passes through unmodified (see "Skip small content" below).
compressor = CodeAwareCompressor(CodeCompressorConfig(min_tokens_for_compression=10))

code = '''
import os
from typing import List

def process_items(items: List[str]) -> List[str]:
    """Process a list of items."""
    results = []
    for item in items:
        if not item:
            continue
        processed = item.strip().lower()
        results.append(processed)
    return results
'''

result = compressor.compress(code, language="python")
print(result.compressed)
# import os
# from typing import List
#
# def process_items(items: List[str]) -> List[str]:
#     """Process a list of items."""
#     results = []
#     # [6 lines omitted]
#     pass
# # [32 tokens compressed. Retrieve more: hash=<cache_key>. Expires in 5m.]

print(f"Compression: {result.compression_ratio:.0%}")  # ~57%
print(f"Syntax valid: {result.syntax_valid}")  # True
```

## Configuration

```python
from headroom.transforms import CodeAwareCompressor, CodeCompressorConfig, DocstringMode

config = CodeCompressorConfig(
    preserve_imports=True,              # Always keep imports
    preserve_signatures=True,           # Always keep function signatures
    preserve_type_annotations=True,     # Keep type hints
    preserve_decorators=True,           # Keep decorators
    docstring_mode=DocstringMode.FIRST_LINE,  # FULL, FIRST_LINE, REMOVE
    target_compression_rate=0.2,        # Keep 20% of tokens
    max_body_lines=5,                   # Lines to keep per function body
    min_tokens_for_compression=100,     # Skip small content
    language_hint=None,                 # Auto-detect if None
    fallback_to_kompress=True,          # Use Kompress for unknown langs
)

compressor = CodeAwareCompressor(config)
result = compressor.compress(code)
```

### Configuration Options

| Option | Default | Description |
|---|---|---|
| preserve_imports | True | Keep all import statements |
| preserve_signatures | True | Keep function/method signatures |
| preserve_type_annotations | True | Keep type hints |
| preserve_decorators | True | Keep decorators |
| docstring_mode | FIRST_LINE | How to handle docstrings: FULL, FIRST_LINE, REMOVE |
| target_compression_rate | 0.2 | Fraction of tokens to keep (0.2 = keep 20%) |
| max_body_lines | 5 | Max lines to keep per function body |
| min_tokens_for_compression | 100 | Skip files smaller than this |
| language_hint | None | Override language detection |
| fallback_to_kompress | True | Use Kompress for unsupported languages. ContentRouter (the proxy and compress()) always sets it to False, so code it routes is never sent to Kompress |
