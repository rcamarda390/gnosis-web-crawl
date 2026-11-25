---
title: "API Reference: SmartCrusherConfig (cont. 1)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use API Reference: SmartCrusherConfig (cont. 1)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-api-reference.md
  - by-subject/headroom/docs/headroom-docs-content-docs-api-reference-2.md
  - by-subject/headroom/docs/headroom-docs-content-docs-api-reference-4.md
---

# API Reference

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use API Reference: SmartCrusherConfig (cont. 1).

## SmartCrusherConfig (cont. 1)

<TypeTable type={{
  min_tokens_to_crush: { type: 'int', description: 'Minimum tokens before applying compression', default: '200' },
  min_items_to_analyze: { type: 'int', description: 'Minimum items before analyzing for compression', default: '5' },
  max_items_after_crush: { type: 'int', description: 'Maximum items to keep after compression', default: '15' },
  variance_threshold: { type: 'float', description: 'Variance threshold for analysis', default: '2.0' },
  uniqueness_threshold: { type: 'float', description: 'Uniqueness threshold for deduplication', default: '0.1' },
  similarity_threshold: { type: 'float', description: 'Similarity threshold for grouping', default: '0.8' },
  preserve_change_points: { type: 'bool', description: 'Preserve significant change points in data', default: 'True' },
  use_feedback_hints: { type: 'bool', description: 'Use TOIN feedback hints for scoring', default: 'True' },
  dedup_identical_items: { type: 'bool', description: 'Deduplicate identical items', default: 'True' },
  first_fraction: { type: 'float', description: 'Fraction of items to keep from the start', default: '0.3' },
  last_fraction: { type: 'float', description: 'Fraction of items to keep from the end', default: '0.15' },
}} />

```python
from headroom import SmartCrusherConfig

config = SmartCrusherConfig(
    min_tokens_to_crush=200,
    max_items_after_crush=15,
    variance_threshold=2.0,
    preserve_change_points=True,
)
```

## CacheAlignerConfig

<TypeTable type={{
  enabled: { type: 'boolean', description: 'Enable/disable cache alignment' },
  useDynamicDetector: { type: 'boolean', description: 'Use dynamic content detector' },
  detectionTiers: { type: '("regex" | "ner" | "semantic")[]', description: 'Detection tiers to apply' },
  extraDynamicLabels: { type: 'string[]', description: 'Additional labels for dynamic content detection' },
  entropyThreshold: { type: 'number', description: 'Entropy threshold for dynamic detection' },
  datePatterns: { type: 'string[]', description: 'Regex patterns for date extraction' },
  normalizeWhitespace: { type: 'boolean', description: 'Normalize whitespace for stable prefix' },
  collapseBlankLines: { type: 'boolean', description: 'Collapse consecutive blank lines' },
  dynamicTailSeparator: { type: 'string', description: 'Separator between static and dynamic content' },
}} />

<TypeTable type={{
  enabled: { type: 'bool', description: 'Enable/disable cache alignment (off by default)', default: 'False' },
  use_dynamic_detector: { type: 'bool', description: 'Use the dynamic content detector', default: 'True' },
  detection_tiers: { type: "list[Literal['regex', 'ner', 'semantic'] ]", description: 'Detection tiers to apply', default: "['regex']" },
  extra_dynamic_labels: { type: 'list[str]', description: 'Additional labels for dynamic content detection', default: '[]' },
  entropy_threshold: { type: 'float', description: 'Entropy threshold for dynamic detection', default: '0.7' },
  date_patterns: { type: 'list[str]', description: 'Regex patterns for date extraction', default: '[...]' },
  normalize_whitespace: { type: 'bool', description: 'Normalize whitespace for stable prefix', default: 'True' },
  collapse_blank_lines: { type: 'bool', description: 'Collapse consecutive blank lines', default: 'True' },
  dynamic_tail_separator: { type: 'str', description: 'Separator between static and dynamic content', default: "'\\n\\n---\\n[Dynamic Context]\\n'" },
}} />

## CacheAlignerConfig (cont. 1)

```python
from headroom import CacheAlignerConfig

config = CacheAlignerConfig(
    enabled=True,
    use_dynamic_detector=True,
    normalize_whitespace=True,
    entropy_threshold=0.7,
)
```
