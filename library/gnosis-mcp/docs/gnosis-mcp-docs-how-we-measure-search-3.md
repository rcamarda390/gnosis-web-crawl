---
title: "How we measure search quality: Three honest gotchas we discovered"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/how-we-measure-search.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use How we measure search quality: Three honest gotchas we discovered."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-how-we-measure-search.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-how-we-measure-search-2.md
---

# How we measure search quality

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/how-we-measure-search.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use How we measure search quality: Three honest gotchas we discovered.

## Three honest gotchas we discovered

We were going to ship the cross-encoder reranker as a "quality knob".
Then we actually measured it. Here's what we found.

### 1. The reranker we ship hurts dev docs

The standard ms-marco-MiniLM-L6 reranker — used by basically every
RAG pipeline online — drops our nDCG from 0.84 to 0.57. Hit@5
collapses from 0.92 to 0.68.

Why? It was trained on web Q&A snippets. It has a stylistic prior for
*answer-shaped* passages and downranks doc-shaped ones. When your
corpus is API references and runbooks, it picks the wrong things.

We don't enable it by default and we say so out loud. You should
test any reranker against your own corpus before turning it on.

### 2. Hybrid search is identical to keyword on most "your-own-docs" corpora

Hybrid (keyword + vector embedding fused via Reciprocal Rank Fusion)
is the *fashionable* approach. We support it, and on the right corpus
it shines. On both SciFact and our own dev docs, hybrid produced
byte-identical top-10 rankings to keyword alone — for an extra
4 ms of vector lookup latency.

When does hybrid actually help? Paraphrase-heavy domains: finance Q&A
(FIQA), argument retrieval (ArguAna), customer-support tickets where
users describe symptoms in their own words. If your queries use the
same words as your docs, BM25 already nails it.

### 3. "Prepend the title to each chunk" — a documented +5 nDCG trick — actually hurt our hybrid by 9.6 points

Lots of RAG guides say to prepend doc title and path to every chunk
before embedding it. Sounds reasonable. We tested it. Keyword
search gained a marginal +0.5 nDCG. Hybrid *lost* 9.6 nDCG —
because the embedder over-weighted the repeated boilerplate, making
all chunks of one doc look identical.

Lesson: every "obvious" RAG improvement should be measured against
your own corpus before shipping.

## What to do with all this

If you're picking a search tool for your AI agent:

1. Measure on your own corpus. Even a small golden set of 20-30
   queries you wrote by hand tells you more than any leaderboard. We
   ship a harness for this — see the
   reproduce section.

2. Default-on means tested. Anything with significant cost (a
   reranker, a larger embedder, a multi-stage pipeline) should justify
   itself on your numbers, not on a paper's.

3. Latency budget matters. A 50-point quality bump that costs
   3 seconds per query is rarely the right trade for an AI agent making
   tool calls in a loop.

4. Honesty beats shiny numbers. Anyone publishing benchmarks
   without listing a metric where they lose, or a config where their
   choice backfires, is selling you something. Ours are above. Now you
   know what we know.

## Reproduce it yourself

Two scripts ship with gnosis-mcp:

```bash
# 1. Public BEIR benchmark — same numbers anyone in IR can compare against
uv run --with beir --with 'gnosis-mcp[embeddings] @ .' \
  python tests/bench/bench_beir.py --dataset scifact

# 2. Your own corpus + your own golden queries
uv run --with 'gnosis-mcp[embeddings,reranking] @ .' \
  python tests/bench/bench_real_corpus.py \
    --corpus ./your-docs \
    --golden ./your-questions.jsonl \
    --modes keyword,hybrid,hybrid+rerank
```

The golden file is one JSON object per line:

```json
{"query": "how does our auth work", "expected_paths": ["docs/auth-guide", "architecture/auth"]}
```

Five minutes to write 20 questions, you've got numbers that mean
something for your team.
