---
title: "Copilot: Session store (CLI / GitHub desktop app) (cont. 4)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Copilot: Session store (CLI / GitHub desktop app) (cont. 4)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-5.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-7.md
---

# Copilot

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Copilot: Session store (CLI / GitHub desktop app) (cont. 4).

## Session store (CLI / GitHub desktop app) (cont. 4)

  These CLI session-store rows, the session.shutdown rollup's
  totalNanoAiu (CLI and VS Code agent host) and copilotCredits on VS Code
  chat-session requests (Copilot Chat 0.69 on) are the only local sources that
  carry an exact credit figure. Older chat sessions, transcripts, the OTel
  agent-traces.db and JetBrains stores never do,
  so on a typical machine most requests have no exact figure at all (#1199).
  Everything unrated is estimated instead: the request's tokens priced at the
  model's listed API rate, converted at 1 credit = $0.01. That is exactly how
  GitHub bills credits, verified against real session-store rows: list rate
  with the cache-read and cache-write split applied, and request_multiplier
  (the legacy premium-request weight) never touches the credit figure. So the
  estimate's accuracy hinges on the source: on Copilot CLI events, which carry
  the cache split, CodeBurn's token pricing landed within about 15% of the
  exact bill; older VS Code chat sessions record prompt and output tokens only, so
  their estimate can land either side of the bill, and the numbers in #1199
  show the gap can reach roughly 2x. A session that carries any exact figure
  is never estimated on top of, because total_nano_aiu already bills that
  request's whole token set.

## Session store (CLI / GitHub desktop app) (cont. 5)

  codeburn plan says so on the headline whenever anything is estimated
  (`~9800 / 20000 AI Credits (estimated; 4 of 473 requests carry GitHub's exact
  figure)), and codeburn status --format json | jq .plans.copilot` carries
  spentCredits (exact only), estimatedCredits (exact plus estimate),
  creditRatedCalls / creditUnratedCalls (requests by behavioral weight; a
  session with any exact figure counts all its requests as rated, so a
  crash-tailed session's last requests may be unrated yet counted as rated),
  creditsIncomplete and a plain
  creditsNote. The bar and percentUsed follow estimatedCredits while any
  request is unrated, and the exact figure once every request carries one.
  For the live authoritative number, use the menubar's GitHub quota endpoint
  (separate system, PR #1200).
- Sync. codeburn sync push holds a copilot session until it has been
  quiet for 24 hours. The reconciliation output is mutable (a residual shrinks
  as rows land, a rollup is dropped once rows cover its leg, a row's pairing
  flips), and the sent-ledger is append-once, so a value sent mid-reconciliation
  could never be corrected at the receiver (#988). Nothing is dropped; the next
  push after the window sends it once, final. A day is conservative: on one
  real store no row ever landed after its session's shutdown (91 sessions,
  median -0.1s), so this can likely be seconds once a second machine agrees.
  Separately, a session is frozen
  into whichever of the two shapes it was FIRST synced in — the raw rollup, or
  rows plus residuals — because the receiver cannot be told to drop what it
  already holds. Both directions matter: a session synced by a pre-store
  version never sends rows, and a session synced as rows never sends the
  rollup that starts serving again once the 90-day age-out prunes them. That is
  a bounded under-count at the receiver in place of an unbounded over-count;
  codeburn sync reset --confirm re-pushes everything under the new breakdown

## Session store (CLI / GitHub desktop app) (cont. 6)

  for anyone who can clear the receiver too.
- Requires Node 22+ (node:sqlite), same as the OTel source.
