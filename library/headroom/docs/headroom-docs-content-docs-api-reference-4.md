---
title: "API Reference: Context management"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use API Reference: Context management."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-api-reference.md
  - by-subject/headroom/docs/headroom-docs-content-docs-api-reference-3.md
  - by-subject/headroom/docs/headroom-docs-content-docs-api-reference-5.md
---

# API Reference

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use API Reference: Context management.

## Context management

Context management is now handled automatically inside the pipeline (live-zone-only compression). Headroom never drops messages from the conversation history; it compresses only the newest content blocks (latest user message, latest tool result) and keeps the cache hot zone — system prompt, tools, and older turns — untouched. Use the headroom_keep_turns / headroom_output_buffer_tokens per-request overrides to tune behavior. The RollingWindowConfig, IntelligentContextConfig, and ScoringWeights classes have been retired from the Python package (from headroom import RollingWindowConfig fails) and from the compression pipeline itself; the TypeScript SDK's HeadroomConfig type still exports the equivalent field names as unused legacy type surface, wired to nothing.

## HeadroomConfig

<TypeTable type={{
  storeUrl: { type: 'string', description: 'Storage URL for metrics database' },
  defaultMode: { type: 'HeadroomMode', description: 'Default compression mode' },
  modelContextLimits: { type: 'Record<string, number>', description: 'Override context limits per model' },
  smartCrusher: { type: 'SmartCrusherConfig', description: 'Smart crusher configuration' },
  cacheAligner: { type: 'CacheAlignerConfig', description: 'Cache aligner configuration' },
  cacheOptimizer: { type: 'CacheOptimizerConfig', description: 'Cache optimizer configuration' },
  ccr: { type: 'CCRConfig', description: 'CCR (Compress-Cache-Retrieve) configuration' },
  prefixFreeze: { type: 'PrefixFreezeConfig', description: 'Prefix freeze configuration' },
  contentRouterEnabled: { type: 'boolean', description: 'Enable content-type routing' },
  generateDiffArtifact: { type: 'boolean', description: 'Generate diff artifacts for debugging' },
}} />

The top-level config object that contains all sub-configurations:

```python
from headroom import HeadroomConfig

config = HeadroomConfig()
config.smart_crusher.min_tokens_to_crush = 100
config.cache_aligner.enabled = True
# Note: rolling_window has been removed — use headroom_keep_turns per-request instead
```

## RelevanceScorerConfig

<TypeTable type={{
  tier: { type: 'RelevanceTier', description: 'Scoring method: "bm25" | "embedding" | "hybrid"' },
  bm25K1: { type: 'number', description: 'BM25 k1 parameter' },
  bm25B: { type: 'number', description: 'BM25 b parameter' },
  embeddingModel: { type: 'string', description: 'Model name for embedding scorer' },
  hybridAlpha: { type: 'number', description: 'Weight for hybrid scoring (0=embedding, 1=bm25)' },
  adaptiveAlpha: { type: 'boolean', description: 'Automatically adapt alpha based on query' },
  relevanceThreshold: { type: 'number', description: 'Minimum relevance score to keep' },
}} />

<TypeTable type={{
  tier: { type: '"bm25" | "embedding" | "hybrid"', description: 'Scoring method', default: '"hybrid"' },
  bm25_k1: { type: 'float', description: 'BM25 k1 parameter (term frequency saturation)', default: '1.5' },
  bm25_b: { type: 'float', description: 'BM25 b parameter (length normalization)', default: '0.75' },
  embedding_model: { type: 'str', description: 'Model name for embedding scorer', default: "'all-MiniLM-L6-v2'" },
  hybrid_alpha: { type: 'float', description: 'Weight for hybrid scoring (0=embedding, 1=bm25)', default: '0.5' },
  adaptive_alpha: { type: 'bool', description: 'Automatically adapt alpha based on query type', default: 'True' },
  relevance_threshold: { type: 'float', description: 'Minimum relevance score to keep', default: '0.25' },
}} />
