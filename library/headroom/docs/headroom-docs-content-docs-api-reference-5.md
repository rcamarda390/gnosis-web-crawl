---
title: "API Reference: CompressResult (TypeScript)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use API Reference: CompressResult (TypeScript)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-api-reference.md
  - by-subject/headroom/docs/headroom-docs-content-docs-api-reference-4.md
  - by-subject/headroom/docs/headroom-docs-content-docs-api-reference-6.md
---

# API Reference

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use API Reference: CompressResult (TypeScript).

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

plan.waste_signals is a plain dict[str, int], not a class instance:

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

## RequestMetrics (Python)

<TypeTable type={{
  request_id: { type: 'str', description: 'Unique request identifier' },
  timestamp: { type: 'datetime', description: 'When the request was processed' },
  model: { type: 'str', description: 'Model name used' },
  tokens_input_before: { type: 'int', description: 'Input tokens before compression' },
  tokens_input_after: { type: 'int', description: 'Input tokens after compression' },
  tokens_output: { type: 'int', description: 'Output tokens from the model' },
  transforms_applied: { type: 'list[str]', description: 'Transforms that were applied' },
}} />

Cost estimates are computed on demand inside HeadroomClient (estimate_cost() on the provider) rather than stored on RequestMetrics.

## Providers

### OpenAIProvider

```python
from headroom import OpenAIProvider

provider = OpenAIProvider()

counter = provider.get_token_counter("gpt-4o")
tokens = counter.count_text("Hello, world!")
limit = provider.get_context_limit("gpt-4o")  # 128000
cost = provider.estimate_cost(input_tokens=1000, output_tokens=500, model="gpt-4o")
```

### AnthropicProvider

```python
from headroom import AnthropicProvider
from anthropic import Anthropic

provider = AnthropicProvider(
    client=Anthropic(),
)

counter = provider.get_token_counter("claude-3-5-sonnet-latest")
tokens = counter.count_messages(messages)  # Accurate count via API
```

### GoogleProvider

```python
from headroom.providers import GoogleProvider

provider = GoogleProvider()
```
