---
title: "Changelog: Fixed (TUI)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (TUI)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-53.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-55.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (TUI).

## Fixed (TUI)

- The interactive dashboard stays responsive during the cold-start background fill, and Ctrl+C exits the TUI at any moment after paint. The progressive cold start introduced by #1109 paints the dashboard from recent files, then runs a background fill that parses the deferred history and writes the per-file session cache. On a real 21k-file corpus that fill's cache save publishes one JSON.stringify + fsync per provider shard in a tight loop, and the whole save held the event loop long enough that Ink's stdin reader never ran - a q or Ctrl+C pressed in the post-paint window was swallowed, not buffered, and the user saw a frozen terminal (#1139, #1141). saveCache now yields to the event loop between every shard write, so the Ink input handler fires between publishes. The yield sits BETWEEN shards, never inside one, so each shard's temp+rename atomicity and the lost-fence cleanup that owns the canonical envelope are preserved; nothing marked seen without being parsed, the kill-safe resume invariant from #1109 is intact, and the floored-parse memo key suffix keeps warm reads byte-identical. The fill still parses every deferred file, so money totals are unchanged. The dashboard's useInput now exits on Ctrl+C through the same path as q, so a raw 0x03 from the terminal lands as soon as the loop breathes. Pinning tests: tests/save-cache-yields.test.ts (a setImmediate probe must interleave with saveCache's shard writes) and tests/dashboard-exit.test.ts (a raw \x03 exits the dashboard the same way q does). The #1109 cold-start one-shots - report, sessions, models, json/csv/markdown, the desktop and menubar payloads - are unchanged.

## Fixed (TUI) (cont. 1)

- The first q during the cold-start background fill renders feedback instead of a silent drain, and a second q exits the same way Ctrl+C does. With the #1142 input fix in place, q pressed during the post-paint fill landed instantly but the exit path drained the fill first - a deterministic ~16.5s silent wait on a 21k-file corpus (#1143). The fill's indexing signal already flows to the dashboard (the #1109 banner reuses it), so the useInput handler now arms a confirmation on the first q while a fill is active and renders Finishing background index so the next launch starts warm - press q or Ctrl+C again to quit now in the footer area, with the second q taking the abrupt path. Ctrl+C is unchanged: it always exits through the abrupt path, and because #1109 made that path kill-safe (nothing marked seen without being parsed, resume converges) the two are equivalent. When the fill completes, the confirmation clears itself so a later q cannot be trapped by a stale flag. q with no fill active exits immediately as before, with no status-line flicker. Pinning tests added to tests/dashboard-exit.test.ts.

## Added

- Copilot AI Credit plans. codeburn plan set copilot-pro (1,500 credits / $15 equivalent, not the $10 sticker), copilot-pro-plus (7,000), copilot-max (20,000), and custom --credits N --provider copilot. Spend is sum(finite nanoAiu) / 1e9. Token-priced costUSD does not fill the credits bar. Claude / cursor / grok / custom-USD plans stay on costUSD. (#943)
- codeburn models --unpriced. The dashboard warns about models that price at $0 and points at codeburn model-alias, but the list itself was hard to get out of the TUI. This filters the plain-stdout models report to exactly those rows, reusing findUnpricedModels so local, free, aliased and price-overridden models are treated the same way the warning treats them, and defaulting that mode's min-cost to 0 so $0 rows are not pre-filtered away. Thanks @kocaemre. (#969)
