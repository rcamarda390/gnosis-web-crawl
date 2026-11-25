---
title: "Changelog: Fixed (cont. 25)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 25)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-33.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-35.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 25).

## Fixed (cont. 25)

- The dashboard no longer crashes with RangeError: Maximum call stack size exceeded on a large session history. Column widths were measured by spreading a per-session key list into Math.max(...), and those lists grow with every session, so past roughly 124,000 entries the call blew V8's argument limit and took the process down before the first frame rendered. The width measurements now fold over the values instead of spreading them, in the dashboard, the plain-text tables, the overview and the sessions report alike. Fixes #1453. (#1460)
- The Overview no longer replaces itself with "This screen hit an error" when the act report has no totals. The realized-savings figure read actReport.data.totals.realizedCostUSD behind a guard on the payload only, so an act report without a totals block threw during render and the section's error boundary latched, and because the desktop app repaints the durable report snapshot instantly on the next launch, a single such payload persisted in localStorage (one written by an older build that answered {}) crashed the Overview on every relaunch. The read now tolerates a missing block and reports $0 saved, which is what the card already shows before the first act report arrives. (#1438)
- The Overview side column stops painting over the models table. Between roughly 1000 and 1190px the Models card's automatic minimum width, about 490px of no-wrap content, exceeded its grid track, so the card overflowed and the side column drew across the Calls column and the sessions card; the viewport media query never caught it because the row sits inside a shell 200px narrower than the window. Cards take a zero minimum width and the body grid uses auto-fit columns with a 420px minimum, so the row stacks on its own width and a tight Calls column scrolls inside its card. Checked from 800 to 1920px in both themes: no overlap, no horizontal spill. (#1471)

## Fixed (cont. 26)

- The Spend page stops freezing with "Maximum update depth exceeded". The Sankey measured its labels, tightened the caps and remeasured, and on some label sets that cycle never settled. Each label is estimated from its full name first and caps tighten only per layout, so the measure loop is guaranteed to end. The app also bundles Inter for text and JetBrains Mono for figures ahead of the platform system fonts, keeping the per-locale CJK fallbacks, so Windows and macOS render the same faces. (#1507)
- The startup splash flame floats on the dark canvas again instead of on a grey checkerboard. Re-encoding splash-loader.webm to halve its size dropped the VP9 alpha plane while leaving the container's alpha_mode flag set, so the checkerboard the source art carries under its transparent pixels became visible. The original alpha-carrying file is restored; the file is 2.5 MB again, because the same CRF with alpha preserved encodes no smaller. (#1482)
- The macOS app icon is the flame at every size, not a bordered thumbnail in Finder lists and System Settings. electron-builder generated all ten icns sizes by downsampling one 1024 px master whose dark-bodied, binary-textured flame covers only the middle of its tile; below 64 px that collapses into a brown square. The bundle now ships a hand-built icon.icns whose 16, 32 and 64 px entries carry a solid orange flame on the same dark rounded tile, with 128 px and above unchanged from the master. (#1482)
