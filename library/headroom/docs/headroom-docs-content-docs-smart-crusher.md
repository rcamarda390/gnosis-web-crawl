---
title: "SmartCrusher"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/smart-crusher.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use SmartCrusher."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-smart-crusher-2.md
---

# SmartCrusher

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/smart-crusher.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use SmartCrusher.

SmartCrusher is Headroom's compressor for JSON tool outputs. This is the compressor that fires automatically when ContentRouter detects JSON arrays.

Lossless-first, not keep/drop-first

  By default SmartCrusher tries a lossless compaction first: if the array is cleanly tabular (a consistent set of keys across items), it re-encodes every item into a compact csv-schema form and keeps it *if that saves at least 30% of the bytes* -- no items are dropped, they're just represented more compactly. Only when that lossless fold doesn't clear the 30% bar (or the array isn't cleanly tabular) does SmartCrusher fall back to the scored keep/drop behavior described below. See headroom/transforms/smart_crusher.py:415-419. Set with_compaction=False on SmartCrusher(...) to force the pre-lossless keep/drop-only path (this is also what Headroom's retention-property tests use).

## How It Works

When the lossy keep/drop path runs, SmartCrusher doesn't blindly truncate arrays -- it scores each item across five dimensions:

1. First/Last items -- Context for pagination and recency
2. Error items -- 100% preservation of error states (never dropped)
3. Anomalies -- Statistical outliers (> 2 standard deviations from the mean)
4. Relevant items -- Matches to the user's query via BM25/embeddings
5. Change points -- Significant transitions in data

On that path, the target size is max_items_after_crush (15 by default): a 1,000-item array becomes ~15 items with all the information the LLM actually needs (measured: a 1,000-item array with with_compaction=False compressed to 16 items).

## What Gets Preserved

| Category | Preserved | Why |
|---|---|---|
| Errors | 100% | Critical for debugging |
| First N | 100% | Context and pagination |
| Last N | 100% | Recency |
| Anomalies | All | Unusual values matter |
| Relevant | Top K | Match user's query |
| Others | Sampled | Statistical representation |

## JSON objects and unchanged values

Object keys are never sampled or dropped: named fields are not interchangeable
array rows. Removing a key without a retrieval marker would make its value
unrecoverable. SmartCrusher instead recurses into each value, so nested arrays
can still use lossless table compaction or CCR-backed row offload, and opaque
strings can still be replaced by retrievable CCR references.

A wide object containing only unchanged values therefore has zero structural
compression savings, regardless of how many keys it contains. This is a
deliberate reversibility tradeoff, not a promise that every large JSON object
will shrink. Key-level offload would need its own retrieval contract before
object-key sampling could safely return.

When recursive processing leaves a valid JSON value unchanged, SmartCrusher
returns its original bytes and sets was_modified=False. This applies to
objects, arrays, and scalars, including whitespace, Unicode escapes, and numeric
representations. Actual structural transformations still use compact JSON
serialization.
