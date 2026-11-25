---
title: "Changelog: Fixed (cont. 4)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 4)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-24.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-26.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 4).

## Fixed (cont. 4)

- A project keeps its identity across providers, and a session count says when it is only a lower bound. The same working directory could split across providers, or a legacy summary with no path could attach to the wrong project. Working-directory identity is preserved through discovery, parsing, caching and aggregation: the same directory coalesces across providers, distinct POSIX paths stay separate, Windows path normalization is preserved, and an ambiguous legacy summary is left unallocated rather than guessed. Where the available history cannot establish unique session identities the count reads "At least N" and the unsupported per-session average is omitted, and a combined-device view says "Session count unavailable" instead of printing a number it cannot stand behind. Project details and charts read the same identities, with collision-safe rows and full-path accessible labels. (#1271) Thanks @avs-io.
- codeburn doctor names the search roots for seven more providers. Forge, Mux, Open Design, OpenClaw, ZCode, Zed and Zerostack exposed no filesystem roots, so doctor could not explain an empty or missing installation for any of them. Each now reports the same paths its discovery code reads, with OpenClaw reporting its agents directory so an existing empty root is distinguishable from a missing one. Vercel AI Gateway stays the network-only exception. Addresses #899. (#1272) Thanks @avs-io.

## Fixed (cont. 5)

- Three layout bugs in Settings and the web dashboard. Opening Privacy & data compressed the desktop Settings navigation rail and clipped its labels even at the default window width; the rail no longer shrinks while the content pane still can. At intermediate browser widths the dashboard header pushed the provider selector and the theme control off the page; overflow stays inside the header controls, labels stay on one line, and the controls take a full-width second row on mobile. And the dashboard's "Most reworked" list could keep a stale row across a period change when filenames repeat, because rows were keyed by path alone; the rank is part of each row's key now. (#1275, #1277, #1280) Thanks @avs-io.
- Disconnecting Copilot in the macOS menu bar stays disconnected. Discoverable credentials reactivated quota tracking on the next refresh or relaunch, so the provider came back however many times it was switched off. The explicit opt-out is persisted, preserved through an automatic refresh, and cleared only when you connect again; credentials and historical usage are untouched, and the Plan tab, Settings and the Capacity Dock now tell an explicit disconnect apart from missing credentials rather than offering OAuth guidance for both. Refs #1273. (#1278) Thanks @avs-io.
- The native Stats view stops calling a selected-period total "today". Lifetime totals were labelled "Sessions today" and "Calls today"; they read "Sessions" and "Calls", with the selected period still named above them. Values and the session-count qualifier are unchanged. (#1279) Thanks @avs-io.
