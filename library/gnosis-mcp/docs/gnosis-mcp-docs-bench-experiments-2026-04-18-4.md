---
title: "Bench experiments — what actually moves retrieval quality: Things we did *not* measure (deliberate)"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/bench-experiments-2026-04-18.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Bench experiments — what actually moves retrieval quality: Things we did *not* measure (deliberate)."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-bench-experiments-2026-04-18.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-bench-experiments-2026-04-18-3.md
---

# Bench experiments — what actually moves retrieval quality

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/bench-experiments-2026-04-18.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Bench experiments — what actually moves retrieval quality: Things we did *not* measure (deliberate).

## Things we did *not* measure (deliberate)

- FIQA/ArguAna full sweep. FIQA has 57 K docs — hybrid ingest is
  ~30 minutes. The expected outcome (hybrid wins by 5-10 nDCG points
  on FIQA, per published baselines) is well-documented in the BEIR paper;
  reproducing it would just confirm what's already known.
- Asymmetric mode (snowflake doc encoder + leaf query encoder).
  Published lift: +0.5 nDCG averaged across BEIR. Trade-off: 5.7× disk
  footprint (110 MB vs 23 MB). Not worth it for a "zero config" default.
- BGE-reranker-base (278 M params). Heavier than the MS-MARCO MiniLM
  but documented as a better domain generaliser. Likely candidate to
  replace the default reranker model — separate experiment to size up
  CPU latency on the larger model.

  Update (same-day re-test, real corpus): BGE-reranker-base also hurts:
  nDCG drops to 0.5333 (vs MS-MARCO's 0.5674, vs keyword's 0.8407)
  and p95 explodes to 15 819 ms (vs MS-MARCO's 2 920 ms, vs keyword's
  6 ms). Confirms that the dev-doc penalty is not a model-choice
  problem — it's a fundamental mismatch between cross-encoders trained
  on MS-MARCO web Q&A and our domain (technical documentation). Looking
  at the top-3 hits per query, both rerankers consistently down-rank
  reference / list / table content and up-rank prose-shaped passages
  (changelog entries, SEO docs, completion notes) because those *look*
  more like web Q&A answers.

  Practical conclusion: until someone trains a reranker on a
  developer-docs distribution, enabling cross-encoder reranking on
  technical documentation hurts retrieval quality and adds 500-2400×
  latency. Don't enable it. Don't ship it as the default. Document
  the trap.

## What this changes in the codebase

Concrete actions, ordered by ROI:

1. docs/benchmarks.md — add a "Reranker on dev docs is harmful"
   warning section. Point users at this bench-experiments file for the
   evidence trail.

2. README.md / docs/config.md (GNOSIS_MCP_RERANK_ENABLED) — add
   a paragraph: "MS-MARCO reranker is tuned for web Q&A. Test against
   your own corpus before shipping; on developer docs we've measured
   -27 nDCG."

3. Default reranker model. Investigate BGE-reranker-base or v2-m3
   as drop-in replacements (separate sizing experiment needed).

4. Title prepending feature — explicitly *not* added as a default.
   If we expose it as a knob, gate to keyword-only mode.

5. Public landing page (gnosismcp.com) — keep the SciFact 0.6712
   number as-is; add a "honest findings" box near the bench table calling
   out the reranker pitfall. This is more valuable for HN credibility than
   any single nDCG number.

## Reproduce these numbers

```bash
# 1. SciFact reranker sweep
uv run --with beir --with 'gnosis-mcp[embeddings,reranking] @ .' \
  python tests/bench/bench_sweep.py --preset reranker-impact-scifact

# 2. Real corpus, three modes
uv run --with 'gnosis-mcp[embeddings,reranking] @ .' \
  python tests/bench/bench_real_corpus.py \
    --corpus /path/to/your/docs \
    --golden tests/bench/golden-knowledge.jsonl \
    --modes keyword,hybrid,hybrid+rerank

# 3. Title-prepending ablation
uv run --with 'gnosis-mcp[embeddings] @ .' \
  python tests/bench/bench_real_corpus.py \
    --corpus /path/to/your/docs \
    --golden tests/bench/golden-knowledge.jsonl \
    --modes keyword,hybrid \
    --title-prepend
```

Results land in bench-results/. Raw JSON includes per-query rankings
for any error-analysis follow-up.
