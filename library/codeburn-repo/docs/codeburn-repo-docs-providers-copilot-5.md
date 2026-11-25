---
title: "Copilot: Session store (CLI / GitHub desktop app) (cont. 2)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Copilot: Session store (CLI / GitHub desktop app) (cont. 2)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-4.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-6.md
---

# Copilot

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Copilot: Session store (CLI / GitHub desktop app) (cont. 2).

## Session store (CLI / GitHub desktop app) (cont. 2)

  is read and every other field ignored. Only success: true anchors; a failed
  or absent compaction falls back to the previous-leg interval. Multiple
  compactions in one leg: the last wins. The stamp rides on the cached rollup
  call as compactedAt.
  *The summarization call, and what the initiator label buys.* The
  compaction's own summarization request DOES write an
  assistant_usage_events row — confirmed on a real store — and where the
  schema has an initiator column that row is labelled 'compaction'. The
  label is read (schema-adaptively, alongside the billing columns) and used for
  exactly two things: the row is subtracted from the leg it belongs to even
  though it commits before the compaction stamp, and it is kept out of per-turn
  pairing, since there is no assistant.message for it to pair with.
  *Bounded over-serve where the label is absent:* the column is missing on
  older stores and NULL on many rows of newer ones (1,504 of 2,509 on one real
  store), and an unlabelled compaction row is indistinguishable from a user
  request — it falls outside the anchored interval while the post-reset rollup
  counts it, so one request per compaction serves twice. A timestamp heuristic
  cannot close that: the request that TRIGGERED the compaction completes
  immediately before it too, so any grace window wide enough to catch the
  summarization row also catches a real request and turns an over-serve into a
  loss.
- Behavioral weight. Rollups and residuals are aggregate accounting: tokens
  and cost count, but never api-call / model-call / turn weight. A store row
  pairs with its per-turn call by timestamp adjacency (2-minute window,
  computed over the full serve set); only unpaired rows — crash-recovered,
  store-only requests — count as calls. The same pairing decides output
  ownership (above). A mis-pair can count one request's output twice, which
  needs an older-CLI crash row inside another request's 2-minute window.

## Session store (CLI / GitHub desktop app) (cont. 3)

- Failure semantics. True absence (ENOENT, no sqlite driver, `no such
  table/column` from pre-store CLI builds) reads as absent — no source, rollups
  rule. Every other failure (locked, EACCES, corrupt, mid-replace) emits the
  source anyway: its parse defers on the busy shape, previously cached rows
  keep serving, and the pass reports incomplete hydration so the daily
  backfill holds its watermark.
- Read order. The store is parsed AFTER every other copilot source in the
  same pass, and a store served from cache that moves during the pass marks
  the pass incomplete. Rows commit strictly before their leg's session.shutdown
  line, so reading the store last makes the row set a superset of anything a
  rollup we read can claim — a session that shuts down mid-pass can no longer
  leave a leg reconciled against rows that had not landed. What is left is the
  harmless direction: a row whose journal partner has not arrived yet serves
  its own tokens and pairs on the next pass.
- Durable cache. Rides the same durableSources union as OTel: still-
  discovered sources are never aged out, and orphans age out at 90 days. A
  deleted store's rows serve as orphans until then. Reconciliation reads only
  cached contents, so deleting or resetting the store never changes served
  totals. A parse-version bump carries every cached entry forward and re-reads
  the live source into it, because a DB that still exists is not a DB that can
  still re-derive its pruned rows.
- Billing metadata. Each row's total_nano_aiu and request_multiplier
  are captured onto the cached call when the store's schema has them (older
  stores parse identically without). Plan math sums finite nanoAiu into
  Copilot AI credits (codeburn plan set copilot-pro). Billing-grade cost
  rewrite of every report is still upstream #890.
