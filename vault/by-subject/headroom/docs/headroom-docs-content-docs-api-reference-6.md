---
title: "API Reference: RequestMetrics (Python)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use API Reference: RequestMetrics (Python)."
relates_to: ["headroom-docs-content-docs-api-reference", "headroom-docs-content-docs-api-reference-5", "headroom-docs-content-docs-api-reference-7"]
---

# API Reference

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use API Reference: RequestMetrics (Python).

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

Cost estimates are computed on demand inside `HeadroomClient` (`estimate_cost()` on the provider) rather than stored on `RequestMetrics`.

---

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

---

## Relevance Scoring

### create_scorer()

Factory function to create scorers:

```python
from headroom import create_scorer

# Auto-select best available scorer
scorer = create_scorer()

# Explicitly choose type
scorer = create_scorer(tier="hybrid", alpha=0.7)
```

### BM25Scorer

Fast keyword-based scoring (zero dependencies):

```python
from headroom import BM25Scorer

scorer = BM25Scorer()
scores = scorer.score_batch(["item 1", "item 2"], "search query")
```

### EmbeddingScorer

Semantic similarity scoring (requires `headroom-ai[relevance]`):

```python
from headroom import EmbeddingScorer, embedding_available

if embedding_available():
    scorer = EmbeddingScorer(model_name="BAAI/bge-small-en-v1.5")
    scores = scorer.score_batch(items, query)
```

### HybridScorer

Combines BM25 and embeddings:

```python
from headroom import HybridScorer

scorer = HybridScorer(alpha=0.5)  # 50% BM25, 50% embedding
scores = scorer.score_batch(items, query)
```

---

## Transforms (Direct Use)

### SmartCrusher

```python
from headroom import SmartCrusher
import json

crusher = SmartCrusher()
result = crusher.crush(content=json.dumps({"results": [...]}), query="user query")
```

### CacheAligner

```python
from headroom import CacheAligner, Tokenizer, OpenAIProvider

provider = OpenAIProvider()
tokenizer = Tokenizer(provider.get_token_counter("gpt-4o"), "gpt-4o")

aligner = CacheAligner()
result = aligner.apply(messages, tokenizer)
```

### TransformPipeline

```python
from headroom import TransformPipeline, SmartCrusher, CacheAligner

pipeline = TransformPipeline(transforms=[
    SmartCrusher(),
    CacheAligner(),
])

# model_limit is required for direct pipeline use — HeadroomClient
# supplies it automatically from the provider's context limits
result = pipeline.apply(messages, "gpt-4o", model_limit=128_000)
```

---
