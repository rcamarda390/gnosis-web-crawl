---
title: "API Reference: RelevanceScorerConfig"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use API Reference: RelevanceScorerConfig."
relates_to: ["headroom-docs-content-docs-api-reference", "headroom-docs-content-docs-api-reference-4", "headroom-docs-content-docs-api-reference-6"]
---

# API Reference

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use API Reference: RelevanceScorerConfig.

## RelevanceScorerConfig

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">

<TypeTable type={{
  tier: { type: 'RelevanceTier', description: 'Scoring method: "bm25" | "embedding" | "hybrid"' },
  bm25K1: { type: 'number', description: 'BM25 k1 parameter' },
  bm25B: { type: 'number', description: 'BM25 b parameter' },
  embeddingModel: { type: 'string', description: 'Model name for embedding scorer' },
  hybridAlpha: { type: 'number', description: 'Weight for hybrid scoring (0=embedding, 1=bm25)' },
  adaptiveAlpha: { type: 'boolean', description: 'Automatically adapt alpha based on query' },
  relevanceThreshold: { type: 'number', description: 'Minimum relevance score to keep' },
}} />

</Tab>
<Tab value="Python">

<TypeTable type={{
  tier: { type: '"bm25" | "embedding" | "hybrid"', description: 'Scoring method', default: '"hybrid"' },
  bm25_k1: { type: 'float', description: 'BM25 k1 parameter (term frequency saturation)', default: '1.5' },
  bm25_b: { type: 'float', description: 'BM25 b parameter (length normalization)', default: '0.75' },
  embedding_model: { type: 'str', description: 'Model name for embedding scorer', default: "'all-MiniLM-L6-v2'" },
  hybrid_alpha: { type: 'float', description: 'Weight for hybrid scoring (0=embedding, 1=bm25)', default: '0.5' },
  adaptive_alpha: { type: 'bool', description: 'Automatically adapt alpha based on query type', default: 'True' },
  relevance_threshold: { type: 'float', description: 'Minimum relevance score to keep', default: '0.25' },
}} />

</Tab>
</Tabs>

---

## CompressResult (TypeScript)

<TypeTable type={{
  messages: { type: 'any[]', description: 'Compressed messages in the same format as input' },
  tokensBefore: { type: 'number', description: 'Token count before compression' },
  tokensAfter: { type: 'number', description: 'Token count after compression' },
  tokensSaved: { type: 'number', description: 'Tokens removed by compression' },
  compressionRatio: { type: 'number', description: 'Ratio of tokens after to tokens before' },
  transformsApplied: { type: 'string[]', description: 'Names of transforms that were applied' },
  ccrHashes: { type: 'string[]', description: 'CCR hashes for Compress-Cache-Retrieve' },
  compressed: { type: 'boolean', description: 'Whether compression was actually applied' },
}} />

## SimulationResult (Python)

<TypeTable type={{
  tokens_before: { type: 'int', description: 'Token count before compression' },
  tokens_after: { type: 'int', description: 'Token count after compression' },
  tokens_saved: { type: 'int', description: 'Tokens removed by compression' },
  transforms: { type: 'list[str]', description: 'Names of transforms that were applied' },
  waste_signals: { type: 'dict[str, int]', description: 'Detected waste in the request (see WasteSignals below)' },
}} />

## WasteSignals (Python)

`plan.waste_signals` is a plain `dict[str, int]`, not a class instance:

<TypeTable type={{
  json_bloat: { type: 'int', description: 'Tokens from JSON blocks over 500 tokens' },
  html_noise: { type: 'int', description: 'Tokens from HTML tags and comments' },
  base64: { type: 'int', description: 'Tokens from base64-encoded blobs' },
  whitespace: { type: 'int', description: 'Tokens from repeated whitespace' },
  dynamic_date: { type: 'int', description: 'Tokens from dynamic dates in the system prompt' },
  repetition: { type: 'int', description: 'Tokens from repeated content' },
  reread: { type: 'int', description: 'Tokens from tool results re-served after already appearing earlier' },
  reread_compressed: { type: 'int', description: 'Subset of reread whose first serve was already compressed away' },
}} />
