---
title: "Changelog: Changed (cont. 4)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Changed (cont. 4)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-20.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-22.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Changed (cont. 4).

## Changed (cont. 4)

- Both apps retire the resident parser after 15 idle minutes and start a new one on demand. The renderer stops polling while the window is hidden, but the serve child stayed resident with its parsed cache, one to two GB on a large corpus. After 15 minutes without a request it is stopped the way a settings restart stops it, without spending the unexpected-death budget, and the next request starts a new resident through the existing lazy path rather than a one-shot, whose snapshot settle window would leave the figure a whole tick behind. A retired parser closes its stdin and gets a bounded grace to publish any held cache window before it is signalled, so retiring no longer discards a coalesced write: flushed 0 of 5 before, 5 of 5 after, for both clients. CODEBURN_SERVE_IDLE_MS and CodeBurnServeIdleSeconds tune or disable it. (#1511)
- A menu bar poll is never answered from the on-disk status snapshot. Inside its settle window the snapshot returns the pre-change payload on purpose, and the resident process then memoized that answer as clean, so after a single write followed by quiet the headline stayed on the old figure until the next write or the five-minute memo cap. The snapshot is for one-shot runs; the resident process already holds the parsed state, so it skips it. (#1511)

## Changed (cont. 5)

- The desktop app reads a size up. A token pass, not a redesign: the type ladder moves one rung (body 12.5 → 14px, secondary 11.5/10.5/9.5 → 12px, panel titles 13 → 15px, the page title 15 → 20px semibold), and a new --fs-eyebrow rung at 11px carries the uppercase, letter-spaced section labels, the only text in the app now under 12px besides keyboard chips and the two-letter provider monogram. The sidebar widens to 220px with 16px gutters, its rows grow to 36px with a 10px icon-to-label gap, 4px between rows and 20px between groups, and the shortcut chip leaves the row for its hover tooltip so a row is an icon and a name. Page padding goes 20 → 32px, card interiors 16 → 20px, and the Plugins empty state joins the normal left-aligned column instead of floating a centred card mid-page. Primary text is near-white in dark (#f4f4f5) and near-black in light (#121214), measured at 12.15:1 against its card in both themes. Card radii, the two-layer card rim and the black-frame-plus-charcoal-card structure are unchanged. Checked in the running app on all eleven sections at 900, 1200 and 1600px in both themes: no text under 12px, no card overlap, no horizontal overflow. (#1485)
