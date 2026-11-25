---
title: "How Compression Works: Quick Start"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/how-compression-works.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use How Compression Works: Quick Start."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-how-compression-works.md
  - by-subject/headroom/docs/headroom-docs-content-docs-how-compression-works-3.md
---

# How Compression Works

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/how-compression-works.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use How Compression Works: Quick Start.

## Quick Start

```ts twoslash
import { compress } from "headroom-ai";

const messages = [
  { role: "system" as const, content: "You are a helpful assistant." },
  { role: "user" as const, content: "Summarize this data" },
  { role: "tool" as const, content: '{"results": [...]}', tool_call_id: "call_1" },
];

const result = await compress(messages);
console.log(`Tokens saved: ${result.tokensSaved}`);
console.log(`Compression ratio: ${result.compressionRatio}`);
```
```python
from headroom import compress

messages = [
    {"role": "user", "content": "Summarize the tool output."},
    {"role": "tool", "tool_call_id": "call_1", "content": large_output},
]
result = compress(messages, model="gpt-4o")
print(result.messages)
print(f"Saved {result.tokens_saved} tokens ({result.compression_ratio:.0%})")
```

## Configuring the Compressor

```ts twoslash
import { compress } from "headroom-ai";

const result = await compress(messages, {
  model: "gpt-4o",
  tokenBudget: 50000,
});

console.log(`Before: ${result.tokensBefore} tokens`);
console.log(`After: ${result.tokensAfter} tokens`);
console.log(`Transforms: ${result.transformsApplied.join(", ")}`);
```
```python
from headroom import CompressConfig, compress

config = CompressConfig(
    compress_user_messages=True,
    protect_recent=0,
    target_ratio=0.5,             # Kompress keep ratio; structural compressors use their own rules
    min_tokens_to_compress=250,
)

result = compress(messages, model="gpt-4o", config=config)
print(f"Saved: {result.tokens_saved} tokens")
print(result.transforms_applied)
```

## Structure Preservation

Headroom doesn't blindly truncate. It identifies what matters in each content type and preserves it:

| Content Type | What's Preserved | What's Compressed |
|---|---|---|
| JSON | Keys, brackets, booleans, nulls, short values, UUIDs | Long string values, whitespace |
| Code | Imports, function signatures, class definitions, types | Function bodies, comments |
| Logs | Timestamps, log levels, error messages, stack traces | Repeated patterns, verbose details |
| Text | High-entropy tokens (IDs, hashes), headers | Low-information content |

## Real Compression Ratios

Compression ratio and latency both depend heavily on the shape of the input
(how redundant the data is, how large the payload is, and -- for Kompress --
what target_ratio is configured). There's no single number that holds
across workloads, so treat the ranges in the table above as directional and
reproduce them on your own traffic with the harnesses in
[benchmarks/](https://github.com/headroomlabs-ai/headroom/tree/main/benchmarks)
(for example compression_benchmark.py, bench_transforms.py,
text_crusher_quality_eval.py). What stays constant across content types is
*what's preserved*:

| Content Type | What's Preserved |
|---|---|
| JSON (large arrays) | All keys, structure |
| Source code (Python) | Signatures, imports |
| Search results | Relevant matches |
| Build logs | Errors, stack traces |
| Plain text | High-entropy tokens |

## Compressing multiple documents

The public compress() API accepts an LLM message list. Put documents in
separate messages or call it once per independent request; this preserves the
same message shape you will send to the provider:

```python
from headroom import compress

messages = [
    {"role": "user", "content": "Compare these documents."},
    {"role": "tool", "tool_call_id": "doc_1", "content": first_document},
    {"role": "tool", "tool_call_id": "doc_2", "content": second_document},
]
result = compress(messages, model="gpt-4o")
```
