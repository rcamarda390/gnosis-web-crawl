---
title: "Eval: Step 2 — interpret"
category: skills
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/eval/SKILL.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Eval: Step 2 — interpret."
relates_to:
  - by-subject/gnosis-mcp/skills/gnosis-mcp-skills-eval-skill.md
  - by-subject/gnosis-mcp/skills/gnosis-mcp-skills-eval-skill-3.md
---

# Eval

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/eval/SKILL.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Eval: Step 2 — interpret.

## Step 2 — interpret

Report as a compact table, using whatever Step 1 or Step 1b actually
emitted. The values below are a worked example from a real-corpus run:

| Metric | Value | Meaning |
|---|---|---|
| Hit@K | 0.92 | 9 of 10 queries find the right doc in the top K results |
| MRR | 0.79 | On average the right doc ranks ~1.3 in the list (1 / 0.79) |
| Precision@K | 0.67 | Of the top 5 results, 67% are relevant |
| nDCG@10 | 0.87 | Ranking quality — Step 1b only; 1.0 is perfect, random baseline is ~0.15 |

A Step 1 fixture run is not worth interpreting this way: it reports
hit_rate_at_k 1.0, mrr 1.0 and mean_precision_at_k 0.75 at k 5 on
every corpus — all ten cases hit. Say that plainly instead of presenting
it as a quality score for the user's docs.

Interpretation thresholds (rough heuristics, corpus-dependent):

- Hit@5 ≥ 0.85 → healthy. Users rarely need to read past position 5.
- Hit@5 0.70-0.85 → acceptable. Keyword-saturated corpus likely; little room to grow without changing the eval set.
- Hit@5 < 0.70 → probably a corpus or chunking problem. Run /gnosis:tune to sweep chunk sizes.
- MRR / Hit@5 ratio < 0.80 → relevant docs exist in top-5 but ranked too low. Try title-prepending or reranking (/gnosis:tune covers both experiments).
- nDCG@10 ≥ 0.85 with Hit@5 = 0.92 on a real-corpus run matches our published 558-doc dev-docs baseline — you're in the same regime as gnosis-mcp's own corpus.

## Step 3 — compare to baseline (mode: default, diff, save)

Baseline lives at ~/.local/share/gnosis-mcp/eval-baseline.json.

If baseline exists (default + diff modes) — illustrative values below;
substitute what the runs actually emitted:

```
Metric       Now       Last (2026-04-18)   Δ
Hit@K        0.9200    0.9200              —
MRR          0.7933    0.7933              —
P@K          0.6680    0.6680              —
```

The baseline stores exactly what Step 1 emitted (cases, hit_rate_at_k,
mrr, mean_precision_at_k, k) — a fixture baseline therefore reads
1.0 / 1.0 / 0.75, not the numbers shown above. A Step 1b run instead
records that mode's hit_at_5, mrr and ndcg_at_10. Keep the two sources
labelled and do not mix them in one baseline: a fixture hit_rate_at_k
diffed against a real-corpus ndcg_at_10 means nothing.

Flag any Δ worse than -2 points in red and explicitly ask the
user if the regression is expected. "Expected" reasons: new corpus
shape, different chunk size, swapped embedder. "Not expected":
accidental regression → investigate before committing the drop.

If no baseline exists (default mode only — first-time run):

```
No baseline found. Save current numbers as baseline? (y/N)
```

On y, write the JSON to ~/.local/share/gnosis-mcp/eval-baseline.json
and confirm. On N, skip — user runs /gnosis:eval save later when
they're happy with a specific state.

save mode: unconditionally overwrite the baseline with current
numbers. Useful after an intentional improvement (e.g., /gnosis:tune
found a better chunk size, user re-ingested, wants to lock in the new
baseline).

## Step 4 — recommendation (default mode)

Based on the numbers, point at the next action. These triggers assume a
Step 1b real-corpus run, or a fixture run diffed against a saved fixture
baseline — a fresh Step 1 run sits at hit_rate_at_k 1.0 and fires none of
them, so do not invent a regression story for it:

| State | Next action |
|---|---|
| Everything green, no regression | "Numbers look healthy. Run /gnosis:ingest <path> --prune after any doc change to keep them that way." |
| Hit@5 dropped > 2 points | "Regression. Run /gnosis:status diag to rule out corruption, then git diff any recent ingest or config changes." |
| Hit@5 healthy but MRR weak | "Ranking is the weak link. /gnosis:tune can test title-prepending — sometimes worth +3 MRR points on keyword-saturated corpora." |
| Hit@5 < 0.70 | "Chunk size or corpus shape issue. /gnosis:tune will sweep chunk sizes 1000-4000 and report the optimum — ~10 min runtime." |
| No regression but first time | "Run /gnosis:eval save to lock these as your baseline. Future runs will diff against this." |
