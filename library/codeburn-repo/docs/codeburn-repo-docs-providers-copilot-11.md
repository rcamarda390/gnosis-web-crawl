---
title: "Copilot: Sharp edges"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Copilot: Sharp edges."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-10.md
---

# Copilot

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Copilot: Sharp edges.

## Sharp edges

- A day sealed on a short store snapshot stays short. Reconciliation
  converges — the residual retires as rows land — but the daily cache seals a
  finalized day once and only re-derives it on a version bump. The two
  realizable ways to seal a short snapshot are both closed: a session that
  shuts down mid-pass (the store is read after every journal, and a
  cache-served store that moves mid-pass holds the watermark) and a compacted
  leg (its interval now starts at the compaction). What remains is a store that
  is behind its journal with no local signal at all — rows pruned, a restore,
  a snapshot taken by something outside this process. There is no detector for
  it: rollup > rows-in-interval is exactly the shape of legitimate partial
  coverage (a store adopted mid-session has it permanently), so fencing on it
  would hold the watermark forever. Stated plainly: that day is a permanent
  under-report and the watermark advances past it. It is not a stall, and the
  next parse's larger derivation cannot reach back to fix it.
- A compaction's own summarization call may serve twice. See the interval
  anchor above; bounded at one request per compaction, direction is over-serve.
- Pairing is ambiguous inside the 2-minute window. A crash-only row within
  two minutes of a request whose own row is missing can pair against it,
  under-counting apiCalls by one. Tokens stay exact.
- A model string that cannot match its rollup's (the empty-model unknown
  key) is invisible to per-model reconciliation, so both representations serve:
  over-serve, never lose.

## Quirks

- toolRequests can be missing or non-array on older sessions; the parser guards against that (copilot.ts:126, :260).
- When outputTokens is missing the parser falls back to char-counting (CHARS_PER_TOKEN = 4, copilot.ts:252-254).
- A single chat may be mirrored across both legacy and transcript paths if the user upgraded; the dedup messageId collision handles this.

## When fixing a bug here

1. Determine which schema reproduces the bug. The two parsers share little code on purpose; do not unify them unless you understand both formats.
2. If the model is misidentified, look at the tool-call ID prefix list and consider whether a new prefix should be added.
3. New fixtures go under tests/fixtures/copilot/ and are referenced from tests/providers/copilot.test.ts.
