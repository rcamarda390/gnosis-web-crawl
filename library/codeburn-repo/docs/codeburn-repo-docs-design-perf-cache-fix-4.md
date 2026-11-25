---
title: "Spec: fast-path snapshot for codeburn status --format menubar-json: Reconciliation with the resident serve --stdio proce"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/perf-cache-fix.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Spec: fast-path snapshot for codeburn status --format menubar-json: Reconciliation with the resident serve --stdio proce."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-perf-cache-fix.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-perf-cache-fix-3.md
---

# Spec: fast-path snapshot for codeburn status --format menubar-json

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/perf-cache-fix.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Spec: fast-path snapshot for codeburn status --format menubar-json: Reconciliation with the resident serve --stdio proce.

## Reconciliation with the resident serve --stdio process (cont. 1)

- serve's memo is in-process and per-server-lifetime; it buys nothing for an
  actual CLI spawn, which is a brand-new process with no memo to hit. The
  disk snapshot is the only thing standing between that spawn and paying the
  full parse+aggregation cost — exactly the case serve.ts's own module
  comment documents as the fallback it exists to catch.
- The concern that motivated re-examining this at all — "a second, weaker
  cache whose invalidation rules lose to serve's whenever it hits first" —
  is addressed by the five correctness fixes in this revision (pricing-config
  hash parity with parser.ts's cacheKey, a synthetic fingerprint for
  network providers, generic directory-shaped-source expansion, gating the
  save on isSessionHydrationComplete(), and anchoring the settle-window
  defer on wall-clock first-mismatch time instead of the corpus-wide newest
  mtime). With those fixed, the snapshot's own freshness check
  (computeCorpusFingerprint, an eager stat sweep over every discovered
  source on every call) is not weaker than serve's watcher-based heuristic
  — if anything it is strictly more precise, since it re-runs discovery and
  re-stats rather than trusting fs.watch coverage that has documented blind
  spots (a root created after the watcher armed, a missed FSEvents
  coalescence). serve's 5-minute hard cap exists as defense-in-depth
  against exactly those watcher blind spots; the disk snapshot doesn't need
  an equivalent hard cap because it isn't exposed to that failure mode in the
  first place.
- No commits upstream of this branch's merge base touch the status-snapshot
  code path (loadStatusSnapshot/saveStatusSnapshot/statusSnapshotSettleMs
  in src/session-cache.ts, or the status --format menubar-json handler in
  src/main.ts) — the two upstream cache commits in that range
  (fix(cache): stop republishing month shards a scoped run never read,
  cache: CODEBURN_CACHE_SCOPE=all forces a full shard read) are both scoped

## Reconciliation with the resident serve --stdio process (cont. 2)

  to saveCache/loadCache's month-shard mechanics, a different layer of
  session-cache.ts entirely. No further rebase-driven reconciliation is
  needed beyond the fixes above.
