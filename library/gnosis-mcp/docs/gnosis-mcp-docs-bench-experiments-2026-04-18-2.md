---
title: "Bench experiments — what actually moves retrieval quality: Experiment 3 — title prepending (real corpus, with --title-pr"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/bench-experiments-2026-04-18.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Bench experiments — what actually moves retrieval quality: Experiment 3 — title prepending (real corpus, with --title-pr."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-bench-experiments-2026-04-18.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-bench-experiments-2026-04-18-3.md
---

# Bench experiments — what actually moves retrieval quality

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/bench-experiments-2026-04-18.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Bench experiments — what actually moves retrieval quality: Experiment 3 — title prepending (real corpus, with --title-pr.

## Experiment 3 — title prepending (real corpus, with --title-prepend)

| Mode | nDCG@10 | Δ vs no-title | Hit@5 |
|---|---:|---:|---:|
| keyword | 0.8459 | +0.005 | 0.92 |
| hybrid | 0.7449 | -0.096 | 0.80 |

Each chunk's content was prefixed with "<title>\n<file_path>\n\n" at
ingest time.

Reading.
- For BM25: title prepending is a marginal positive — the title's keyword
  weight reinforces matches.
- For dense (hybrid): title prepending hurts. The embedder is a
  fixed-output sentence encoder; adding boilerplate dilutes the chunk's
  semantic centroid. All chunks of the same doc end up clustering tightly
  (because they share the title prefix), reducing the ability to
  distinguish *which* chunk is most relevant.

Practical implication: if we ever default-enable title prepending,
gate it on retrieval mode (only with keyword-only). In hybrid mode, keep
content pure.

## Experiment 4 — why does hybrid not help?

Across BEIR SciFact (5 183 docs, 300 queries) and our /knowledge corpus
(558 docs, 25 queries), keyword and hybrid produced identical
top-10 rankings. This is real, not a bug in the bench harness — query
latency for hybrid is verifiably higher (vector lookup ran), but RRF
fusion of (BM25 ranking, dense ranking) collapses to the BM25 ranking
when both arms surface the same doc set.

When would hybrid actually help?
- Paraphrase-heavy queries (FIQA finance, ArguAna argument retrieval)
- Synonym-heavy domains (medical, legal)
- Cross-lingual or code-text corpora

For our distribution (developer docs with shared vocabulary between
queries and content), BM25 is already near the ceiling. Dense retrieval
adds latency without lift.

Practical implication: ship hybrid as opt-in (already true), and
recommend it only when users describe their queries as "natural-language
questions about specialised content."

## Experiment 5 — chunk size sweep (same corpus, keyword mode, verified 2×)

On the same real corpus, varying GNOSIS_MCP_CHUNK_SIZE (in characters —
not tokens) and re-running each config fresh:

| Chunk size (chars) | ≈ tokens | nDCG@10 | MRR | Hit@5 | p95 | Ingest |
|---:|---:|---:|---:|---:|---:|---:|
| 1000 | ~300 | 0.8557 | 0.8067 | 0.92 | 30 ms | 592 s |
| 1500 | ~450 | 0.8529 | 0.7967 | 0.92 | 7 ms | 234 s |
| 1800 | ~540 | 0.8702 | 0.7933 | 0.92 | (outlier) | 304 s |
| 2000 | ~600 | 0.8702 | 0.7933 | 0.92 | 7 ms | 210 s |
| 2200 | ~660 | 0.8502 | 0.7933 | 0.92 | 8 ms | 202 s |
| 3000 | ~900 | 0.8459 | 0.7880 | 0.92 | 7 ms | 182 s |
| 4000 (old default) | ~1200 | 0.8407 | 0.7813 | 0.92 | 7 ms | 171 s |

The peak is a verified 1800-2000 char plateau — re-ran both twice,
0.8702 reproduces exactly. Drops at both ends. The mechanism, confirmed
by per-query inspection: when chunk size matches the typical topic-coherent
block length in our corpus (a single section or subsection of a guide),
BM25 gets clean term density. Smaller chunks fragment a section across
several chunks (terms spread thin); larger merge unrelated sections
together (term density diluted by surrounding noise).

This mirrors the Feb 2026 chunking systematic analysis finding that the
256-512 token range is the sweet spot for most corpora — 2000 chars
≈ 600 tokens sits at the top of that band.

Action taken: lowered the GNOSIS_MCP_CHUNK_SIZE default from 4000
to 2000 in v0.11.0-dev. Single-line code change, +3 nDCG free, no
latency cost.
