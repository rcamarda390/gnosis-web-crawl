---
title: "API Reference: Relevance Scoring"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use API Reference: Relevance Scoring."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-api-reference.md
  - by-subject/headroom/docs/headroom-docs-content-docs-api-reference-5.md
  - by-subject/headroom/docs/headroom-docs-content-docs-api-reference-7.md
---

# API Reference

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use API Reference: Relevance Scoring.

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

Semantic similarity scoring (requires headroom-ai[relevance]):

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

## Errors

| Exception | Meaning |
|-----------|---------|
| HeadroomError | Base class for all errors |
| HeadroomConnectionError | Cannot reach proxy |
| HeadroomAuthError | 401 from proxy |
| HeadroomCompressError | Compression failed (includes statusCode, errorType) |
| ConfigurationError | Invalid configuration |
| ProviderError | Provider issues |
| StorageError | Storage failures |
| TokenizationError | Token counting failed |
| CacheError | Cache operations failed |
| ValidationError | Validation failures |
| TransformError | Transform execution failed |

Use mapProxyError(status, type, message) to convert proxy error responses to the correct class.

| Exception | Meaning |
|-----------|---------|
| HeadroomError | Base class for all Headroom errors |
| ConfigurationError | Invalid config values |
| ProviderError | Provider issue (unknown model, etc.) |
| StorageError | Database issue |
| CompressionError | Compression failed (rare) |
| ValidationError | Setup validation failed |

All exceptions include a details dict with additional context.

## Utilities

### Tokenizer

```python
from headroom import Tokenizer, count_tokens_text, count_tokens_messages, OpenAIProvider

provider = OpenAIProvider()
token_counter = provider.get_token_counter("gpt-4o")

# Quick counting
tokens = count_tokens_text("Hello, world!", token_counter)

# With tokenizer instance
tokenizer = Tokenizer(token_counter, "gpt-4o")
tokens = tokenizer.count_text("Hello")
tokens = tokenizer.count_messages(messages)
```

### generate_report()

Generate an HTML report from stored metrics:

```python
from datetime import datetime, timedelta, timezone
from headroom import generate_report

path = generate_report(
    store_url="sqlite:////absolute/path/to/headroom.db",
    output_path="report.html",
    start_time=datetime.now(timezone.utc) - timedelta(days=1),
)  # returns the path to the generated HTML file
```
