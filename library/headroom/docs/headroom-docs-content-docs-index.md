---
title: "Introduction"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/index.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Introduction."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-index-2.md
---

# Introduction

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/index.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Introduction.

Headroom compresses everything your AI agent reads -- tool outputs, database results, file reads, RAG retrievals, API responses -- before it reaches the LLM. The model sees less noise, responds faster, and costs less.

## Quick preview

```ts twoslash
import { compress } from 'headroom-ai';

const messages = [
  { role: 'user' as const, content: 'Analyze these results' },
];

const result = await compress(messages, { model: 'gpt-4o' });
// compressionRatio is tokensAfter / tokensBefore, so savings is 1 - ratio.
console.log(`Saved ${result.tokensSaved} tokens (${((1 - result.compressionRatio) * 100).toFixed(0)}%)`);
```
```python
from headroom import compress
from openai import OpenAI

messages = [{"role": "user", "content": "Analyze these results"}]

result = compress(messages, model="gpt-4o")

client = OpenAI()
response = client.chat.completions.create(
    model="gpt-4o",
    messages=result.messages,
)
print(f"Saved {result.tokens_saved} tokens ({result.compression_ratio:.0%})")
```

## What gets compressed

| Content type | What happens | Typical savings |
|---|---|---|
| JSON arrays (tool outputs) | Statistical analysis keeps errors, anomalies, boundaries | varies with array size and redundancy |
| Source code | AST-aware compression preserves signatures, collapses bodies | opt-in; disabled by default |
| Build/test logs | Keeps failures and errors, drops passing noise | varies with log verbosity |
| Search results | Ranks by relevance, keeps top matches | varies with result set size |
| Plain text | ModernBERT token classification removes redundancy | varies with redundancy |
| Git diffs | Preserves change hunks, drops unchanged context | varies with diff size |
| Images | ML router selects optimal resize/quality tradeoff | varies with image content |

Savings depend heavily on how repetitive the content is -- see
[Benchmarks](https://github.com/docs/benchmarks) and the reproducible scenario table below for
measured numbers on real workloads.

## Where Headroom fits

```
Your Agent / App
    |
    |  tool outputs, logs, DB reads, RAG results, file reads, API responses
    v
 Headroom  <-- proxy, Python library, TS SDK, or framework integration
    |
    v
 LLM Provider  (OpenAI, Anthropic, Google, Bedrock, 100+ via LiteLLM)
```

Headroom works as a transparent proxy (zero code changes), a Python function (compress()), a TypeScript function (compress()), or a framework integration (LangChain, Agno, Strands, LiteLLM, Vercel AI SDK, MCP).

## Real-world results

Headroom is built for the scenario that matters most in agent workflows: a
single critical error or fact buried inside a large, mostly-routine tool
output. SmartCrusher preserves error items, anomalies (values outside normal
statistical range), and first/last boundaries by construction -- not by
keyword matching, but by statistical analysis of field variance -- so the
signal survives even when the surrounding noise is compressed away
aggressively.

Measured on local, seeded test data built from real MCP server output
formats, run through the default compress() configuration
(protect_recent=4). These are not production telemetry, and they are
reproducible:

| Scenario | Before | After | Savings |
|---|---|---|---|
| Code search (100 results) | 17,199 | 13,597 | 21% |
| SRE incident debugging | 55,957 | 24,340 | 57% |
| Codebase exploration | 58,801 | 33,895 | 42% |
| GitHub issue triage | 46,067 | 32,429 | 30% |

```bash
uv run python benchmarks/index_proof_table.py --seed 20260902
```

Token counts are from the gpt-5.6 tokenizer. The corpus is generated, so the
exact before/after counts move slightly with the seed; the savings hold across
seeds (Code search 21%, SRE 56--57%, triage 29--30%, exploration 41--50% over
five seeds). Savings depend on how repetitive your tool output is, so treat
these as a shape, not a promise.

See [Benchmarks](https://github.com/docs/benchmarks) for the wider suite.

## Key Features

## Framework Integrations

## Nothing is lost

Compressed content goes into the CCR store (Compress-Cache-Retrieve). The LLM gets a headroom_retrieve tool and can fetch full originals when it needs more detail. Compression is aggressive but reversible.
