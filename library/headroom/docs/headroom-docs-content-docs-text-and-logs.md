---
title: "Text & Log Compression"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/text-and-logs.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Text & Log Compression."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-text-and-logs-2.md
---

# Text & Log Compression

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/text-and-logs.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Text & Log Compression.

Headroom provides specialized compressors for text-based content that isn't JSON or source code. Each one understands the structure of its content type and preserves what the LLM needs while dropping the noise.

| Compressor | Input Type | What It Preserves | Typical Savings |
|---|---|---|---|
| SearchCompressor | grep/ripgrep output | Relevant matches, file diversity | 80-95% (measured ~91% on a synthetic 40-file corpus) |
| LogCompressor | Build/test logs | Errors, stack traces, summaries | 85-95% (measured ~93% on a synthetic 1,000-line log) |
| DiffCompressor | Unified diffs | Changed lines, context | 60-80% (measured ~70% on a multi-file diff) |
| TextCrusher | General text | Relevant sentences, anchors | 30-60% (its target_ratio defaults to 0.5; measured ~50% on real docs prose) |
| KompressCompressor | General text fallback | Learned token scoring via ONNX | Highly variable -- target_ratio defaults to None ("model decides"), which measured only 6-24% on real prose; an explicit target_ratio=0.5 measured ~40%. There is no fixed default range; see benchmarks/text_crusher_quality_eval.py. |

## SearchCompressor

Compresses search results (grep, ripgrep, ag) while keeping the matches that matter.

```python
from headroom.transforms import SearchCompressor

search_results = """
src/utils.py:42:def process_data(items):
src/utils.py:43:    \"\"\"Process items.\"\"\"
src/models.py:15:class DataProcessor:
src/models.py:89:    def process(self, items):
... hundreds more matches ...
"""

compressor = SearchCompressor()
result = compressor.compress(search_results, context="find process")

print(f"Compressed {result.original_match_count} matches to {result.compressed_match_count}")
print(result.compressed)
```

What gets preserved:
- Exact query matches (lines containing the search term)
- High-relevance matches (scored by BM25 similarity)
- File diversity (results from different files are kept)
- First/last matches (context from start and end)

### Configuration

```python
from headroom.transforms import SearchCompressor, SearchCompressorConfig

config = SearchCompressorConfig(
    max_total_matches=30,       # Cap total matches kept across all files
    max_matches_per_file=5,     # Cap matches kept per file (diversity)
    max_files=15,               # Cap number of distinct files kept
    boost_errors=True,          # Prioritize lines that look like errors
    context_keywords=["auth"],  # Extra terms to bias selection toward
)

compressor = SearchCompressor(config)
```

## LogCompressor

Compresses build and test output while preserving errors, warnings, and summaries.

```python
from headroom.transforms import LogCompressor

build_output = """
===== test session starts =====
collected 500 items
tests/test_foo.py::test_1 PASSED
... hundreds of passed tests ...
tests/test_bar.py::test_fail FAILED
AssertionError: expected 5, got 3
===== 1 failed, 499 passed =====
"""

compressor = LogCompressor()
result = compressor.compress(build_output)

print(result.compressed)
print(f"Compression ratio: {result.compression_ratio:.1%}")
```

What gets preserved:
- Errors and failures (any line with ERROR, FAILED, Exception)
- Warnings
- Full stack traces for debugging
- Test/build summary lines
- Section headers (structural markers like =====)

What gets dropped:
- Hundreds of PASSED lines
- Verbose success output
- Repeated patterns

Omission markers count ERROR, FAIL, WARN, and INFO levels only among the dropped lines, not the full input. An error retained in the compressed output is therefore not advertised as omitted. Debug, trace, and unclassified lines are not listed in the level breakdown.
When only debug, trace, or unclassified lines are dropped, the marker is simply [N lines omitted], without a severity breakdown.

result.stats continues to report whole-input totals; the marker's narrower counts do not change those statistics. CCR still retains the exact original log when enabled.
