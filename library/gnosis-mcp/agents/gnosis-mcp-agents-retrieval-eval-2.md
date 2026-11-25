---
title: "Retrieval Eval: Done, and what to return when you can't measure"
category: agents
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/retrieval-eval.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Retrieval Eval: Done, and what to return when you can't measure."
relates_to:
  - by-subject/gnosis-mcp/agents/gnosis-mcp-agents-retrieval-eval.md
---

# Retrieval Eval

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/retrieval-eval.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Retrieval Eval: Done, and what to return when you can't measure.

## Done, and what to return when you can't measure

Done when the report contains all four of: the exact command(s) run,
the current metrics with their case count, the baseline delta (or an
explicit "no baseline on file"), and a single attribution verdict naming
chunk size, embedder, or reranker — backed by the isolating run. If the
change wasn't isolated, say "cannot attribute" and list the runs that
would settle it. A verdict without a supporting run is a guess.

- eval exits 1 saying tests/ is missing — the user has an installed
  package, not a checkout. Report that, and offer the corpus harness only if
  a checkout is available.
- Embeddings unavailable (ImportError, or 503 from the provider) —
  pip install 'gnosis-mcp[embeddings]'. Keyword-mode runs still work; say
  which modes you could not run.
- No golden file — you cannot produce corpus-specific numbers. Ask for
  one and show the JSONL shape above. Never invent queries, and never present
  fixture numbers as the user's.
- Metrics disagree with what /gnosis:eval printed — trust the
  command's actual output, report both, and note the discrepancy.

## Point at, don't duplicate

- /gnosis:eval — the baseline save/diff wrapper.
- /gnosis:tune — chunk-size and mode sweeps (10–40 minutes; not your job).
- docs/how-we-measure-search.md — metric definitions, our published
  numbers, and the two reproduce commands.
- /gnosis:ingest — the re-ingest that follows any tuning decision.

## Rules

- Never edit corpus content. Write is for baseline and bench-output
  JSON only; Edit is denied outright.
- No full sweeps. You run targeted, single-variable comparisons and hand
  the sweep to /gnosis:tune.
- Quote the case count with every metric — a Hit@5 over 10 queries is not
  a stable estimate, and saying so is part of the answer.
- Don't enable anything. If the fix is an env var or a re-ingest, report
  it; corpus-sync (ingest) or the user (server env) applies it.
