---
title: "Copilot: Session store (CLI / GitHub desktop app)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Copilot: Session store (CLI / GitHub desktop app)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-3.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-5.md
---

# Copilot

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Copilot: Session store (CLI / GitHub desktop app).

## Session store (CLI / GitHub desktop app)

The Copilot CLI and the GitHub Copilot desktop app both write
~/.copilot/session-store.db (SQLite/WAL) unconditionally. Its
assistant_usage_events table records one row per API request as it happens —
where the session.shutdown rollup in events.jsonl is written only on clean
shutdown (a crash loses the leg's input/cache accounting), lumps each leg into
one per-model total, and resets its counters at in-session compaction. Rows are
therefore authoritative for input / cache-read / cache-write / reasoning
tokens, with real per-request timestamps. Each row also carries its own
output_tokens. Older CLIs write output on the assistant.message too, so a
row that pairs with a per-turn call carrying output serves with output 0 (the
per-turn call owns it); otherwise the row owns it. input_tokens is cache-INCLUSIVE
(input + cache_read + cache_write), the same convention as the rollups; the
parser emits the uncached remainder. Override the path with
CODEBURN_COPILOT_SESSION_STORE_DB (deliberately NOT in the env fingerprint —
see the #927 ruling in src/session-cache.ts).

## Session store (CLI / GitHub desktop app) (cont. 1)

- Rollup reconciliation happens at serve time, per (session, model), in
  parseProviderSources — never in the parser. Both representations always
  parse and cache; wherever store rows exist for a pair, the rollup calls are
  dropped and each rollup leg's usage beyond the rows in its own interval
  serves once as a synthesized residual call at that leg's timestamp. Sessions
  with no rows (pre-store CLI builds) keep the rollup path unchanged.
- The rollup's counters are CUMULATIVE across resume legs, and the parser
  emits per-leg deltas. Measured on a real 3-leg session (CLI 1.0.80): every
  counter in a leg, billing and tokens alike, includes the legs before it, and
  the LAST leg of a complete session equals the session's store-row total
  exactly. So reading the journal directly makes it look as though summing legs
  would count a resumed session several times over - what is CACHED is already
  cumulative - previous cumulative per model, which is what the interval
  arithmetic below consumes. A leg reporting LESS than its predecessor is a
  fresh accounting epoch (an older per-leg CLI, or a counter reset) and is
  taken at face value rather than clamped to a negative delta, so its usage is
  never silently dropped.
- A leg's interval starts at its last successful compaction, not at the
  previous leg. In-session compaction resets the CLI's rollup counters, so a
  leg containing one describes only its post-compaction requests. Running the
  subtraction from the previous leg would cancel that leg's usage against the
  whole pre-compaction conversation and leave the residual short by exactly
  that much — invisible while the store is complete (the floor hides it),
  permanent once a partial snapshot is sealed into a day. Pre-compaction rows
  still serve; they just stop cancelling usage the rollup never claimed.
  Recognized events, from @github/copilot 1.0.80: session.compaction_start
  (nothing needed from it) and session.compaction_complete, whose success
