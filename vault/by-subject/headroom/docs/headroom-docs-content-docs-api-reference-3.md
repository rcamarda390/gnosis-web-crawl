---
title: "API Reference: SmartCrusherConfig"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use API Reference: SmartCrusherConfig."
relates_to: ["headroom-docs-content-docs-api-reference", "headroom-docs-content-docs-api-reference-2", "headroom-docs-content-docs-api-reference-4"]
---

# API Reference

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use API Reference: SmartCrusherConfig.

## SmartCrusherConfig

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">

<TypeTable type={{
  enabled: { type: 'boolean', description: 'Enable/disable the smart crusher' },
  minItemsToAnalyze: { type: 'number', description: 'Minimum items before analyzing for compression' },
  minTokensToCrush: { type: 'number', description: 'Minimum tokens before applying compression' },
  varianceThreshold: { type: 'number', description: 'Variance threshold for analysis' },
  uniquenessThreshold: { type: 'number', description: 'Uniqueness threshold for deduplication' },
  similarityThreshold: { type: 'number', description: 'Similarity threshold for grouping' },
  maxItemsAfterCrush: { type: 'number', description: 'Maximum items to keep after compression' },
  preserveChangePoints: { type: 'boolean', description: 'Preserve change points in data' },
  useFeedbackHints: { type: 'boolean', description: 'Use feedback hints for scoring' },
  toinConfidenceThreshold: { type: 'number', description: 'TOIN confidence threshold' },
  relevance: { type: 'RelevanceScorerConfig', description: 'Relevance scoring configuration' },
  anchor: { type: 'AnchorConfig', description: 'Anchor selection configuration' },
  dedupIdenticalItems: { type: 'boolean', description: 'Deduplicate identical items' },
  firstFraction: { type: 'number', description: 'Fraction of items to keep from the start' },
  lastFraction: { type: 'number', description: 'Fraction of items to keep from the end' },
}} />

</Tab>
<Tab value="Python">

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

</Tab>
</Tabs>

## CacheAlignerConfig

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">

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

</Tab>
<Tab value="Python">
