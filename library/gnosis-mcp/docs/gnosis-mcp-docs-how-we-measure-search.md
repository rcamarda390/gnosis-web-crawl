---
title: "How we measure search quality"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/how-we-measure-search.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use How we measure search quality."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-how-we-measure-search-2.md
---

# How we measure search quality

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/how-we-measure-search.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use How we measure search quality.

A plain-English guide to the numbers in our benchmarks. No prior IR
background assumed.

If you've ever stared at a table full of nDCG@10, MRR, Hit@5 and
wondered which one to actually care about — this is for you.

## The librarian thought experiment

Forget search engines for a minute. Imagine a really good librarian.

You walk up and say: *"I'm setting up Stripe webhooks for a Shopify
store — where do I start?"*

A great librarian doesn't read your mind. She has shelves of books, no
time to read them all, and a few minutes to put 5–10 of the most
relevant ones in your hands. The question is: how good was her stack?

Every search-quality metric is a different way of grading her stack.
Once you have the picture, the rest of the page is easy.

## Hit@5 — *"Did she put the right book in the top five?"*

The simplest metric. For each of your questions, look at the first 5
results. Did at least one *useful* one show up?

If you ask 100 questions and 92 of them have a useful book in the top 5,
Hit@5 = 0.92.

That's literally it. This is the metric that tracks how often a real
user finds what they're looking for, because most people don't scroll
past the first handful.

| Hit@5 | What it feels like |
|---|---|
| 0.50 | Half the time you're frustrated and rephrasing the query |
| 0.70 | Decent — most queries land |
| 0.85 | Good — you stop noticing search exists |
| 0.92+ | You can rely on it without thinking |

On our own docs corpus, gnosis-mcp scores 0.92. The librarian gets
the right book in your hands 23 times out of 25.

## MRR — *"How high up on the stack was the right book?"*

Hit@5 is binary: did it work or not. MRR is "yeah, but how high?"

If the right answer is the first book on the stack, that's a 1.0 — perfect.
If you had to pick up the second book to find it, that's a 0.5. Third
book, 0.33. Fifth book, 0.20. Bury it past book ten, you score zero.

Average across all your questions and you get the MRR.

| MRR | Average position of the first hit |
|---|---|
| 1.0 | Always #1 |
| 0.7 | Usually 1 or 2 |
| 0.5 | Usually around 2 |
| 0.3 | Usually around 3-4 |

Our MRR on real dev docs is 0.81 (after v0.11's chunk-size tune —
it was 0.78 before). The right answer is the first result you click,
most of the time.

## nDCG@10 — *"Was the whole stack in a sensible order?"*

The most informative metric, and the one IR researchers obsess over.

Hit@5 doesn't care about order. MRR only cares about the first hit.
nDCG@10 grades the whole top-10, with relevant books at the top
worth more than relevant books at the bottom.

Range: 0.0 to 1.0. A 1.0 means *the perfect ordering* — every relevant
book exactly in the right slot. Real systems live in 0.5–0.85.

| nDCG@10 | Verdict |
|---|---|
| 0.40 | The library is a mess but you'll find it eventually |
| 0.55 | Search basically works |
| 0.70 | Good — what most well-built systems hit |
| 0.85+ | Very good — the librarian *knows* the collection |

Our keyword search hits 0.87 on real dev docs (v0.11, with
GNOSIS_MCP_CHUNK_SIZE=2000). That's firmly in "very good" territory
without doing anything fancy.

## p95 latency — *"How long until the slow 5% finish?"*

Switching gears: this is about speed, not quality.

If you run a thousand queries and sort them by how long they took, p95
is the 950th one — the *unlucky* tail. Median (p50) is what your average
query feels like. p95 is what the slow ones feel like.

Why the unlucky tail? Because every modern app reads from a search
index in the inner loop. If 5% of queries take 3 seconds instead of
30 milliseconds, that's the user experience that ends up in support
tickets.

| p95 | Feels like |
|---|---|
| < 50 ms | Instant — you can search on every keystroke |
| 50 – 200 ms | Snappy |
| 200 ms – 1 s | Noticeable wait |
| 1 s+ | Visible delay, breaks flow |

gnosis-mcp's p95 on a 558-doc corpus is 7 ms. Practically free.
Adding a cross-encoder reranker pushes it to 2 900 ms — which is why
the reranker is *off* by default.
