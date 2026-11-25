---
title: "Spec: fast-path snapshot for codeburn status --format menubar-json: Debounce design decision"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/perf-cache-fix.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Spec: fast-path snapshot for codeburn status --format menubar-json: Debounce design decision."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-perf-cache-fix.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-perf-cache-fix-3.md
---

# Spec: fast-path snapshot for codeburn status --format menubar-json

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/perf-cache-fix.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Spec: fast-path snapshot for codeburn status --format menubar-json: Debounce design decision.

## Debounce design decision

Per operator direction: once a real corpus change is detected, don't
recompute/re-hash immediately — coalesce a rapidly-churning file (a streaming
assistant turn can touch its transcript many times a second) into one
recompute once things go quiet, rather than paying the full parse+aggregation
cost on every single poll of a burst.

Existing patterns checked first, as directed, before inventing a new one:
- parser.ts's PROGRESS_SAVE_THROTTLE_MS (5s) throttles partial-cache
  saves during a cold hydration — a *throttle* (rate-limit repeated writes),
  not a settle/debounce (wait for quiet before trusting a value). Different
  problem shape.
- parser.ts's parseBurstWindowMs() / CODEBURN_PARSE_BURST_MS — the
  closest match in spirit and the one this fix's statusSnapshotSettleMs()
  mirrors directly: a small, capped, env-overridable numeric knob computed
  fresh from process.env on each call.
- dashboard.tsx has a UI-input debounce, but it's a setTimeout-based
  interaction debounce scoped to one long-lived TUI process. `codeburn
  status` is a fresh, short-lived CLI process per poll (that's the whole
  reason the in-memory caches don't help it) — a setTimeout cannot survive
  across separate process invocations, so a wall-clock age check (`Date.now()
  - lastTouchedMs < window`) is the only mechanism that composes with a
  stateless CLI. This is also exactly the idiom cache-refresh-lock.ts
  already uses for lock staleness (age = wallNow() - mtimeMs), so it's a
  mirror of that pattern, not a new one.

## Debounce design decision (cont. 1)

Where it was NOT put: the first implementation attempt added the settle
check directly inside reconcileFile (deferring an 'appended'/'modified'
verdict on a fresh mtime by returning 'unchanged'). That combination has a
correctness bug: once the outer status-snapshot layer sees a real corpus
fingerprint change, it recomputes via the full pipeline — but if
reconcileFile itself defers and reports 'unchanged' for the still-fresh
file, the recompute produces the SAME (stale) result, which then gets
persisted under the NEW corpus fingerprint. Because the outer snapshot only
ever compares fingerprints (not wall-clock time), that stale result would
then be served forever for that fingerprint — the settle window would
never get a chance to expire and trigger a real re-read, since nothing
would make the fingerprint change again without a further write. Caught by
this fix's own test before landing. reconcileFile was reverted to its
original, unmodified form.

## Debounce design decision (cont. 2)

Where it actually lives: entirely inside the status-snapshot layer this
fix already introduces, which is the one place with the wall-clock context
needed to expire correctly:
- computeCorpusFingerprint now also returns newestMtimeMs — the newest
  mtime observed across every discovered source in that pass (0 when there
  are none).
- session-cache.ts's `loadStatusSnapshot(corpusFingerprint, newestMtimeMs,
  queryKey)`: on a fingerprint mismatch (real change detected), if
  Date.now() - newestMtimeMs < statusSnapshotSettleMs() it still returns
  the stored (pre-change) payload — deferred, not stale-forever, because the
  caller is told NOT to persist a new snapshot in that case (the old
  baseline survives on disk). The very next poll after writes actually
  stop — once the freshest file's mtime ages past the window — sees the
  same fingerprint mismatch with no grace period left, recomputes for real,
  and persists the settled result. No update is ever masked permanently, it
  is only ever delayed by at most the window.
- Interval chosen: 2000ms, env-overridable via
  CODEBURN_STATUS_SNAPSHOT_SETTLE_MS (capped at 60_000ms, mirroring
  CODEBURN_PARSE_BURST_MS's cap). Rationale: long enough to coalesce a
  streaming turn's rapid successive appends into one recompute; short enough
  that the menubar's displayed numbers don't visibly lag a user's real
  activity by more than ~2s. This is a tunable UX judgment call, not hard
  science — flagged explicitly for review.
