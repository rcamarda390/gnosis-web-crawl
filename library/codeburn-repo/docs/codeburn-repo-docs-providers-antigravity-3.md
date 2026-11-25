---
title: "Antigravity: Accuracy (cont. 1)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/antigravity.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Antigravity: Accuracy (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-antigravity.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-antigravity-2.md
---

# Antigravity

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/antigravity.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Antigravity: Accuracy (cont. 1).

## Accuracy (cont. 1)

- Exact: call count, input, output, thinking and cache-read tokens, from
  both .db files and the RPC. Cache read is separate from input (it is often
  larger), so it is priced at the cache-read rate on top of input.
- Estimated: the model of .db calls that carry only a placeholder. The
  standalone app writes model_enum=MODEL_PLACEHOLDER_M16 and
  gemini-pro-default, with no display name. CodeBurn maps the placeholder
  through a small table taken from the app's own GetAvailableModels catalog
  (6 Oct 2026, app 2.19.1): M16 and M37 are Gemini 3.1 Pro (High), M36
  Gemini 3.1 Pro (Low), M84 Gemini 3.5 Flash (High), M18 Gemini 3 Flash,
  M35 Claude Sonnet 4.6, M26 Claude Opus 4.6 (Thinking). These calls carry
  costIsEstimated, because a later app build can repoint a placeholder.
  .pb calls resolve the placeholder through the live catalog at parse time
  and are not flagged. Gemini 3.1 Pro prices as gemini-3.1-pro-preview:
  $2/M input, $12/M output, $0.20/M cache read, and $4/$18/$0.40 per request
  whose prompt (input + cache read) reaches 200,000 tokens. Google's rule is
  "over 200k", so a prompt of exactly 200,000 gets the higher rate one token
  early; the shared threshold check uses >= for every tiered provider.
- Timestamps: ChatStartMetadata.created_at when present. Standalone-app
  rows leave it out; they take the time of the generation's first step
  (steps.metadata #1), which equals created_at to the second wherever both
  exist. The file mtime is the last resort.
- A placeholder that is in neither the table nor the live catalog stays
  unpriced and shows as $0 under codeburn models --unpriced.

## Caching

Custom file cache at $CODEBURN_CACHE_DIR/antigravity-results.v<n>.json (version 8, defaults to ~/.cache/codeburn/). The unsuffixed antigravity-results.json is left for older binaries; a matching-version copy is adopted once and never overwritten. The cache is also used as the data source when the RPC endpoint is unavailable, not just as an optimization. Bumping the cache version forces a recompute.

## Deduplication

Per <cascadeId>:<responseId> for RPC data. The status line fallback collapses
repeated identical usage snapshots, ignores singleton intermediate snapshots
when a later stabilized usage total is observed for the same conversation, and
uses positive deltas for monotonic snapshots so cumulative counters are not
double-counted.

## Quirks

- .pb conversations need the live process. .db conversations are read straight from SQLite; .pb ones only through the RPC, so with Antigravity closed they come from the results cache. After a cache-version bump, a .pb cascade missing from the new file is served from the previous version's file (stored with mtimeMs: -1) until a run with Antigravity open re-fetches it.
- ~/.gemini/antigravity-backup is not scanned. On the machine checked it held only a copy of a conversation also under antigravity and antigravity-ide, which the cascade-id dedup would drop anyway.
- Antigravity CLI has a shorter capture window than the desktop app. agy
  exposes its language server only while the CLI session is active. The status
  line hook closes that gap for future sessions; older CLI .pb files still
  cannot be priced exactly unless an RPC snapshot was captured.
- The 16 MB cap on RPC responses is necessary because individual cascades can balloon. Raising it risks OOM on the user's machine.

## When fixing a bug here

1. Reproducing the full provider path requires Antigravity running locally.
   The unit tests cover process flag parsing and wrapped/unwrapped RPC response
   extraction, but they do not stand up a live Antigravity RPC endpoint.
2. Before any change, capture a sample protobuf response (anonymized) so future regressions can be tested against a recording.
3. If the bug is "no data after Antigravity update", the protobuf schema may have shifted. The parser's response handling is the place to look.
4. If the bug is "stale data", check whether the RPC is reachable; the cache fallback can mask connectivity issues.
