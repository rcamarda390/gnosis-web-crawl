---
title: "API Reference"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use API Reference."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-api-reference-2.md
---

# API Reference

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use API Reference.

Complete API reference for the Headroom Python and TypeScript SDKs.

## HeadroomClient

The main entry point for the Headroom SDK.

<TypeTable type={{
  baseUrl: { type: 'string', description: 'Base URL for the Headroom proxy' },
  apiKey: { type: 'string', description: 'API key for authentication' },
  timeout: { type: 'number', description: 'Request timeout in milliseconds' },
  fallback: { type: 'boolean', description: 'Return original messages on failure instead of throwing' },
  retries: { type: 'number', description: 'Number of retry attempts on failure' },
}} />

```ts twoslash
import { HeadroomClient } from 'headroom-ai';

const client = new HeadroomClient({
  baseUrl: 'http://localhost:8787',
  apiKey: 'your-api-key',
  timeout: 30_000,
  fallback: true,
  retries: 2,
});
```

Constructor Parameters

<TypeTable type={{
  original_client: { type: 'OpenAI | Anthropic', description: 'The underlying LLM client', default: 'Required' },
  provider: { type: 'Provider', description: 'Token counting provider', default: 'Required' },
  default_mode: { type: '"audit" | "optimize"', description: 'Default compression mode', default: '"audit"' },
  store_url: { type: 'str | None', description: 'Storage URL for metrics database', default: 'None' },
  config: { type: 'HeadroomConfig | None', description: 'Compression and cache alignment settings (set config.smart_crusher / config.cache_aligner)', default: 'Default config' },
  enable_cache_optimizer: { type: 'bool', description: 'Enable provider-specific cache optimization', default: 'True' },
  enable_semantic_cache: { type: 'bool', description: 'Enable query-level semantic caching', default: 'False' },
  model_context_limits: { type: 'dict[str, int]', description: 'Override context limits per model', default: '{}' },
}} />

## HeadroomClient (cont. 1)

```python
from headroom import HeadroomClient, OpenAIProvider, HeadroomConfig, SmartCrusherConfig, CacheAlignerConfig
from openai import OpenAI

client = HeadroomClient(
    original_client=OpenAI(),
    provider=OpenAIProvider(),
    default_mode="optimize",
    config=HeadroomConfig(
        smart_crusher=SmartCrusherConfig(min_tokens_to_crush=100),
        cache_aligner=CacheAlignerConfig(enabled=True),
    ),
)
```

## chat.completions.create()

Create a chat completion with optional optimization.

The TypeScript SDK uses compress() to optimize messages before sending them to your LLM client:

```ts twoslash
import { compress } from 'headroom-ai';

const result = await compress(messages, {
  model: 'gpt-4o',
  tokenBudget: 100_000,
});

// Then pass result.messages to your LLM client
```

Accepts all standard OpenAI/Anthropic parameters plus Headroom-specific overrides:

<TypeTable type={{
  headroom_mode: { type: '"audit" | "optimize" | "simulate"', description: 'Override mode for this request', default: 'Client default' },
  headroom_query: { type: 'str', description: 'Query for relevance scoring', default: 'None' },
  headroom_output_buffer_tokens: { type: 'int', description: 'Reserve tokens for output', default: '4000' },
  headroom_keep_turns: { type: 'int', description: 'Keep last N turns uncompressed', default: '2' },
}} />

```python
response = client.chat.completions.create(
    model="gpt-4o",
    messages=[...],
    headroom_mode="optimize",
    headroom_keep_turns=5,
)
```

headroom_tool_profiles has no effect in 0.37.0

  headroom_tool_profiles is accepted but not currently wired through
  TransformPipeline.apply(), so passing it changes nothing. To keep
  specific tool outputs from being compressed as aggressively, use
  config.smart_crusher.max_items_after_crush or
  config.smart_crusher.enabled = False instead — see
  [Compression Too Aggressive](https://github.com/docs/troubleshooting#compression-too-aggressive).

## chat.completions.simulate()

Preview optimization without making an API call.

```python
plan = client.chat.completions.simulate(
    model="gpt-4o",
    messages=[...],
)

print(f"Tokens: {plan.tokens_before} -> {plan.tokens_after}")
print(f"Savings: {plan.tokens_saved/plan.tokens_before*100:.1f}%")
print(f"Transforms: {plan.transforms}")
```

Returns: SimulationResult
