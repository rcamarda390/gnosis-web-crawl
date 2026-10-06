---
title: "How Compression Works: Configuring the Compressor"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/how-compression-works.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use How Compression Works: Configuring the Compressor."
relates_to: ["headroom-docs-content-docs-how-compression-works"]
---

# How Compression Works

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/how-compression-works.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use How Compression Works: Configuring the Compressor.

## Configuring the Compressor

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">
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
</Tab>
<Tab value="Python">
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
</Tab>
</Tabs>

## Structure Preservation

Headroom doesn't blindly truncate. It identifies what matters in each content type and preserves it:

| Content Type | What's Preserved | What's Compressed |
|---|---|---|
| **JSON** | Keys, brackets, booleans, nulls, short values, UUIDs | Long string values, whitespace |
| **Code** | Imports, function signatures, class definitions, types | Function bodies, comments |
| **Logs** | Timestamps, log levels, error messages, stack traces | Repeated patterns, verbose details |
| **Text** | High-entropy tokens (IDs, hashes), headers | Low-information content |

## Real Compression Ratios

Compression ratio and latency both depend heavily on the shape of the input
(how redundant the data is, how large the payload is, and -- for Kompress --
what `target_ratio` is configured). There's no single number that holds
across workloads, so treat the ranges in the table above as directional and
reproduce them on your own traffic with the harnesses in
[`benchmarks/`](https://github.com/headroomlabs-ai/headroom/tree/main/benchmarks)
(for example `compression_benchmark.py`, `bench_transforms.py`,
`text_crusher_quality_eval.py`). What stays constant across content types is
*what's preserved*:

| Content Type | What's Preserved |
|---|---|
| JSON (large arrays) | All keys, structure |
| Source code (Python) | Signatures, imports |
| Search results | Relevant matches |
| Build logs | Errors, stack traces |
| Plain text | High-entropy tokens |

## Compressing multiple documents

The public `compress()` API accepts an LLM message list. Put documents in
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

## What Happens Under the Hood

When you call `compress()`, here is the full sequence:

1. **Safety gates** -- protected tools, recent turns, frozen cache prefixes, and minimum-size rules decide what may change.
2. **Content detection** -- Magika when available plus deterministic pattern matching identifies the content type.
3. **Structural compression** -- format-specific handlers compact JSON, logs, search results, tables, configuration, HTML, and other recognized structures.
4. **Fallback compression** -- Kompress handles eligible text when its runtime is available; a no-saving or failed transform passes the original through.
5. **CCR storage in proxy flows** -- when CCR is enabled, originals for marker-bearing compression are retained for later retrieval. `--lossless` and `--no-ccr` intentionally use different contracts; see [Reversible Compression](/docs/ccr).

<Callout type="info" title="Zero-config by default">
  The pipeline works out of the box with no configuration. All detection, routing, and compression happens automatically. Configuration is available when you need fine-grained control.
</Callout>
