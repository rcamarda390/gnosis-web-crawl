---
title: "Spec: fast-path snapshot for codeburn status --format menubar-json"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/perf-cache-fix.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Spec: fast-path snapshot for codeburn status --format menubar-json."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-perf-cache-fix-2.md
---

# Spec: fast-path snapshot for codeburn status --format menubar-json

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/perf-cache-fix.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Spec: fast-path snapshot for codeburn status --format menubar-json.

## Problem

codeburn status --format menubar-json was measured taking 25-90+ seconds per
call, with no speedup on a repeat call against an unchanged, freshly-warmed
cache. The initial working hypothesis was a missing mtime/size gate ahead of
per-file content hashing.

Direct re-investigation on the reporter's own machine (live sample
profiling of the installed codeburn status --format menubar-json binary
against the real ~386MB session-cache.v7.json) found:

- The per-source-file change-detection gate hypothesized as missing
  already exists and is correct: reconcileFile/fingerprintFile
  in src/session-cache.ts compare dev/ino/mtimeMs/sizeBytes and skip
  re-reading/re-hashing any unchanged source transcript. There is no
  content-hashing step anywhere in that gate.
- The actual dominant, reproducible cost on a repeat call is re-parsing the
  entire monolithic on-disk session cache file itself (JSON.parse of the
  ~386MB blob showed as ~20% of sampled CPU time in isolation) plus re-running
  the full aggregation pipeline (buildMenubarPayloadForRange in
  src/usage-aggregator.ts: day-aggregation, optimize scan, PR/branch
  attribution, model efficiency) over the entire requested period on every
  call.
- Every existing in-memory reuse layer (parser.ts's sessionCache Map +
  CACHE_TTL_MS, session-cache.ts's cacheMemo) is process-local. The
  menubar app spawns a fresh CLI process per poll, so none of those layers
  ever pay off for this command — each poll starts cold regardless of how
  recently the identical query was answered.

## Fix

Add a small, disk-persisted status snapshot keyed by (a) a cheap,
content-free corpus fingerprint and (b) a serialization of the resolved
query.

The corpus fingerprint is a stat-only pass (discoverAllSessions +
fingerprintFile per discovered source — the exact same `dev/ino/mtimeMs/
sizeBytes signal reconcileFile` already uses per source transcript) hashed
into one string, with no session-cache.json read/parse and no
transcript content read. This is deliberately NOT a fingerprint of the
on-disk session-cache.v*.json file itself — that file only gets rewritten
*after* a real parse runs, so gating on its own fingerprint would only ever
change in response to a parse the gate is supposed to be allowed to skip,
permanently masking real source-file changes behind a stale snapshot (caught
by a first implementation attempt's own test: appending new session content
between two identical-query calls did not change the result). Fingerprinting
the discoverable sources directly avoids that trap.

codeburn status --format menubar-json computes this fingerprint before
doing any parse/aggregation work; on a fingerprint+query match (or a
still-settling match, see Debounce below) it serves the persisted payload
directly (a handful of stat() calls, no JSON.parse of the corpus, no
aggregation). On any real mismatch (settled new session activity, or a
different query) it falls through to today's full computation and then
persists the new result for the next poll.

## Fix (cont. 1)

One correctness subtlety caught while implementing this: Claude
SessionSource.path (from discoverAllSessions) is a project directory,
not a leaf transcript file — every other provider's path IS the leaf
file/DB it parses. A directory's own mtime only moves when an entry is
added/removed, not when an existing file inside it is rewritten in place, so
fingerprinting Claude sources at the directory level would miss real content
changes to files that already existed at discovery time. computeCorpusFingerprint
expands each Claude source to its actual .jsonl files first (the same
collectJsonlFiles walk scanProjectDirs already uses) before fingerprinting.
