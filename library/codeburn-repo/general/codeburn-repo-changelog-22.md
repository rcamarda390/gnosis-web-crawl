---
title: "Changelog: Changed (cont. 6)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Changed (cont. 6)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-21.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-23.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Changed (cont. 6).

## Changed (cont. 6)

- The desktop app had a measured design pass: one type ladder, one screen header, one motion layer. Thirty-six audit items were fixed and re-measured by an independent pass. Eight type sizes instead of eighteen with nothing off the ladder, one header on all eleven screens, spacing on tokens, and zero clipping or overflow at 900, 1200 and 1680px in both themes. The light theme goes from seventeen contrast failures to none and is the default on a fresh install, with an explicit choice always honoured. Lucide icons replace text glyphs at one stroke and one size per context, Escape closes every overlay through one hook, and easing and duration tokens drive section fades, drawer and modal exits, popovers, hover and press states and one focus ring, all off under reduced motion and animating only opacity and transform. The frame is new: a near-black plane behind the sidebar and top bar, a three-step surface ramp, and a card system the Plugins and Plans pages are rebuilt on, with the Plans page's connection state no longer flipping a connected provider to disconnected on a single slow poll. (#1459, #1485)
- The session drawer, the refresh indicator and the Plugins page lead with a sentence instead of a wall of figures. The drawer opens with one sentence putting the session's cost against the median of the list it came from, then three tiles, the model and task category bars, and the token and branch detail folded. The "Refreshing selected view" banners and the Overview hero caption that pushed content down during a refresh are gone: a 2px hairline under the top bar lights for every in-flight fetch in every section and a small icon beside "refreshed Ns ago" spins while busy, so a refresh moves nothing on screen and the screen reader announces only the state change. The empty Plugins screen is one centered card saying what the first plugin will do, with the existing install flow behind a link rather than a second floating button. (#1444, #1445, #1447)

## Changed (cont. 7)

- Every desktop Settings pane keeps a bounded column and rows that do not squeeze. Cards stretched with the window, so on a wide display a control could sit 1300px from its label and an intro line ran past 140 characters. All panes now share one left-aligned column, 760px wide and 980px for Projects, Aliases and Pricing which hold wide rows, and one text measure; rows stack on their own width instead of on a viewport rule the 900px minimum window can never reach, and a long path in Projects no longer overflows its pane. The Privacy & data pane joins the same title-and-hint-on-the-left, control-on-the-right row pattern every other pane uses instead of its own layout, and its rows share one left edge with real icons. In dark mode the secondary button gains a face and a border from two new tokens, so it is no longer invisible on the plugin install dialog; light is unchanged. (#1501, #1511)
- The desktop shell stops re-rendering the whole tree once a second. AppMain owned a wall-clock setInterval(1000) that existed only so the footer could print "refreshed Ns ago", but every tick re-rendered the sidebar, the hero, the daily chart, the heatmap and every table 60 times a minute whether or not any data had changed. The per-second tick now lives in a leaf RefreshedAt component that owns just that label, and the shell itself re-renders only on real state changes plus a 15-second day check that fires exactly when the local calendar rolls over. That rollover matters because the overview memo keys bake in a today/month boundary, so midnight must produce one re-render to keep "Today" honest. Renderer render-count regressions are pinned by a churn test that fails if the shell re-renders on the per-second tick or on same-day clock checks. (#1352) Thanks @ozymandiashh.
