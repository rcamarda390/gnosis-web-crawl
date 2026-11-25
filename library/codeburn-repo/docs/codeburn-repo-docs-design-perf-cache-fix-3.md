---
title: "Spec: fast-path snapshot for codeburn status --format menubar-json: Scope"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/perf-cache-fix.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Spec: fast-path snapshot for codeburn status --format menubar-json: Scope."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-perf-cache-fix.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-perf-cache-fix-2.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-perf-cache-fix-4.md
---

# Spec: fast-path snapshot for codeburn status --format menubar-json

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/perf-cache-fix.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Spec: fast-path snapshot for codeburn status --format menubar-json: Scope.

## Scope

- src/parser.ts: add computeCorpusFingerprint(providerFilter?) — reuses
  the already-imported discoverAllSessions and fingerprintFile, plus the
  already-defined collectJsonlFiles for the Claude directory-expansion
  case above. Returns { hash, newestMtimeMs }.
- src/session-cache.ts: add `loadStatusSnapshot(corpusFingerprint,
  newestMtimeMs, queryKey) / saveStatusSnapshot(corpusFingerprint,
  newestMtimeMs, queryKey, payload) and the statusSnapshotSettleMs()` knob
  (one status-snapshot.<queryKeyHash>.json file per distinct query in the
  cache dir — so concurrent callers with different queryKeys never evict
  each other — atomic temp+rename write with a CAS re-read guard against a
  slower/older write clobbering a newer one, best-effort — a failed read/
  write just falls back to a full recompute). reconcileFile is unchanged.
- src/main.ts: in the status command's --format menubar-json branch,
  build a query key from the resolved period/day/days range, provider,
  project/exclude filters, optimize/timeline flags, and Claude config source;
  check the snapshot before calling buildMenubarPayloadForRange, and save
  after a real (non-deferred) compute. The --scope combined device-pull
  enrichment stays live (uncached) on every call — it is not the reported
  bottleneck and already has its own best-effort fallback.
- Not touched: buildMenubarPayloadForRange internals, reconcileFile, the
  devices command (different call site, not the reported symptom),
  --format json/terminal status output (not the menubar's polled path).

## Acceptance

- Given an unchanged on-disk session corpus and an identical query, a second
  codeburn status --format menubar-json call returns byte-identical output
  to the first, sourced from the snapshot (no corpus re-parse).
- Given new session activity between two calls, a call made while the change
  is still within the settle window is deferred (serves the last settled
  snapshot); a call made once the change has aged past the window reflects
  the new data. The snapshot never serves stale results indefinitely.
- --scope combined vs --scope local from the same underlying query still
  differ only in the combined field; local never gains a stray combined
  key from a prior combined call's snapshot (the snapshot never stores the
  live device-enrichment result).

## Secondary finding: dual kqueue watches on /

Scoping call: out of scope for this fix, filed as a separate follow-up.
This investigation could not confirm this as a cause of the latency (flat FD
count over an 8s observation window) and it is orthogonal to the cache
read/write path this fix touches — it would live in whichever file-watch
setup code owns the fs-watcher init (not session-cache.ts), and needs its
own fs_usage/dtrace reproduction under sudo, which wasn't available in
this session either. No code change made for it here.

## Reconciliation with the resident serve --stdio process

This fix originally targeted a genuine gap: a fresh CLI spawn per menubar poll
had no cross-process reuse story at all. That premise changed after this was
opened — src/serve.ts now keeps a resident query server warm for the
desktop app, with a request-level outputMemo (capped at 5 minutes, cleared
on any config-fingerprint change) validated by root filesystem watchers
(startRootWatchers/classifyRootReuse), and falls back to a fresh CLI spawn
only when that in-process path is unavailable or refuses the command.

Decision: keep this disk snapshot, scoped explicitly to that fallback
spawn path (and any other one-shot invocation of `status --format
menubar-json outside the desktop app's serve` connection), rather than drop
it. Reasoning:
