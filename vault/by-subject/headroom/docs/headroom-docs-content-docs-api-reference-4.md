---
title: "API Reference: CacheAlignerConfig (cont. 1)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use API Reference: CacheAlignerConfig (cont. 1)."
relates_to: ["headroom-docs-content-docs-api-reference", "headroom-docs-content-docs-api-reference-3", "headroom-docs-content-docs-api-reference-5"]
---

# API Reference

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use API Reference: CacheAlignerConfig (cont. 1).

## CacheAlignerConfig (cont. 1)

<TypeTable type={{
  enabled: { type: 'bool', description: 'Enable/disable cache alignment (off by default)', default: 'False' },
  use_dynamic_detector: { type: 'bool', description: 'Use the dynamic content detector', default: 'True' },
  detection_tiers: { type: "list[Literal['regex', 'ner', 'semantic']]", description: 'Detection tiers to apply', default: "['regex']" },
  extra_dynamic_labels: { type: 'list[str]', description: 'Additional labels for dynamic content detection', default: '[]' },
  entropy_threshold: { type: 'float', description: 'Entropy threshold for dynamic detection', default: '0.7' },
  date_patterns: { type: 'list[str]', description: 'Regex patterns for date extraction', default: '[...]' },
  normalize_whitespace: { type: 'bool', description: 'Normalize whitespace for stable prefix', default: 'True' },
  collapse_blank_lines: { type: 'bool', description: 'Collapse consecutive blank lines', default: 'True' },
  dynamic_tail_separator: { type: 'str', description: 'Separator between static and dynamic content', default: "'\\n\\n---\\n[Dynamic Context]\\n'" },
}} />

```python
from headroom import CacheAlignerConfig

config = CacheAlignerConfig(
    enabled=True,
    use_dynamic_detector=True,
    normalize_whitespace=True,
    entropy_threshold=0.7,
)
```

</Tab>
</Tabs>

## Context management

Context management is now handled automatically inside the pipeline (live-zone-only compression). Headroom never drops messages from the conversation history; it compresses only the newest content blocks (latest user message, latest tool result) and keeps the cache hot zone — system prompt, tools, and older turns — untouched. Use the `headroom_keep_turns` / `headroom_output_buffer_tokens` per-request overrides to tune behavior. The `RollingWindowConfig`, `IntelligentContextConfig`, and `ScoringWeights` classes have been retired from the Python package (`from headroom import RollingWindowConfig` fails) and from the compression pipeline itself; the TypeScript SDK's `HeadroomConfig` type still exports the equivalent field names as unused legacy type surface, wired to nothing.

## HeadroomConfig

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">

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

</Tab>
<Tab value="Python">

The top-level config object that contains all sub-configurations:

```python
from headroom import HeadroomConfig

config = HeadroomConfig()
config.smart_crusher.min_tokens_to_crush = 100
config.cache_aligner.enabled = True
# Note: rolling_window has been removed — use headroom_keep_turns per-request instead
```

</Tab>
</Tabs>
