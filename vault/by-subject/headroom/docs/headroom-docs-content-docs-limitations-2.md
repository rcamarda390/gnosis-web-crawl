---
title: "Limitations: Code Compression"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/limitations.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Limitations: Code Compression."
relates_to: ["headroom-docs-content-docs-limitations", "headroom-docs-content-docs-limitations-3"]
---

# Limitations

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/limitations.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Limitations: Code Compression.

## Code Compression

Headroom includes an AST-aware CodeCompressor (tree-sitter, 11 languages: Python, JavaScript, TypeScript, Go, Rust, Java, C, C++, Perl, C#, PHP) but it is gated behind safety protections that prevent it from firing in most real-world scenarios. This is intentional.

**Why code mostly passes through:**

1. **Size gates, not a word count**: a message under `min_tokens` (50 tokens by default; savings profiles set this anywhere from 10-250) is skipped, and a block under `min_chars_for_block_compression` (500 characters) is skipped -- both measured in tokens/characters, never words (`headroom/transforms/content_router.py:4806,1596`)
2. **Recent code protection** (`protect_recent_code=4`): Code in the last 4 messages is never compressed
3. **Analysis intent protection** (`protect_analysis_context=True`): If the most recent user message contains keywords like "analyze", "review", "explain", "fix", "debug" -- ALL code in the conversation is protected

**Why this is the right default**: Code is almost always fetched because the user wants to work with it. Compressing function bodies would remove exactly what they need.

**Where code savings come from**: Headroom compresses code in the live zone — the newest tool outputs and content blocks — with the AST-aware CodeCompressor, while keeping recent and analysis-context code fully intact. It never drops messages from the conversation history or strips function bodies.

**Override**: Set `protect_analysis_context=False` in `ContentRouterConfig` for aggressive code compression. Requires `headroom-ai[code]` for tree-sitter.

## JSON Compression Constraints

### What Gets Compressed

- Arrays of **dicts**: Full statistical analysis with adaptive K (Kneedle algorithm)
- Arrays of **strings**: Dedup + adaptive sampling + error preservation
- Arrays of **numbers**: Statistical summary + outlier/change-point preservation
- **Mixed-type** arrays: Grouped by type, each group compressed independently
- **Nested** objects: Recursed into, arrays within are compressed (up to depth 5)

### What Passes Through

- Arrays below 5 items (`min_items_to_analyze`)
- Content below 200 tokens (`min_tokens_to_crush`)
- Bool-only arrays
- JSON objects without array values
- Malformed JSON (silently passes through, no error)

### Edge Cases

- **NaN/Infinity** in numeric fields: Filtered out before statistics are computed
- **Nesting depth > 5**: Inner arrays not examined for compression
- **Mixed-type arrays with small groups**: Groups below `min_items_to_analyze` are kept as-is

## Safety Gates

All compressors follow the same principle: **fail gracefully, return original content unchanged**.

- Invalid JSON passes through (no error raised)
- AST parse failure falls back to the original content, unchanged
- Compression that makes output larger returns the original
- A missing optional dependency (tree-sitter) causes a passthrough with a warning log
- Errors are logged at WARNING level and never propagated to callers

<Callout type="warning" title="LLMLingua was removed">
LLMLingua is not part of Headroom 0.37.0. The `[llmlingua]` extra was removed
in 0.9.x with no live code path using it (`pyproject.toml:115`); text
compression today goes through the Kompress (ModernBERT ONNX) path instead,
which fails open the same as every other compressor.
</Callout>

## Adaptive K: How Item Retention Works

SmartCrusher does not use fixed K values. It uses information-theoretic sizing:

1. **Kneedle algorithm** on bigram coverage curves finds the point where adding more items stops providing new information
2. **SimHash** fingerprinting detects near-duplicate items
3. **zlib validation** ensures the subset captures the full set's diversity

The resulting K is split: 30% from array start, 15% from end, 55% for importance-scored items.

**Safety guarantees (additive, never dropped):**

- Error items (containing "error", "exception", "failed", "critical") -- across ALL array types
- Numeric anomalies (> 2 standard deviations from mean)
- String length anomalies (> 2 standard deviations from mean length)
- Change points (sudden shifts in running values)

These are kept even if they exceed the K budget.
