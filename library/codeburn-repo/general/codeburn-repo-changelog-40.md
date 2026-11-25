---
title: "Changelog: Fixed (menubar) (cont. 7)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (menubar) (cont. 7)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-39.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-41.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (menubar) (cont. 7).

## Fixed (menubar) (cont. 7)

- The menu bar Settings window opens on screen. It was centered at a placeholder size and then grew, so it could land half off the display. It is created at its real size, centered on the active screen, and its frame is remembered only when it was fully visible. (#1517)
- Changing the menu bar app's language is applied in place, so the data-access prompt does not come back every time. macOS resets the "access data from other apps" permission whenever the app quits, and macOS also holds whoever asked LaunchServices to open an app responsible for it, so a menu bar quit and reopened by the desktop app was a new process under a new responsible process and the prompt returned on every language change. The language is applied without a relaunch; a menu bar older than the release that ships this still gets the quit and reopen, and the desktop app waits for the replacement process rather than a matcher the dying one still satisfied. (#1511, #1517)
- Simplified and Traditional Chinese resolve in the packaged menu bar. The .lproj directory names did not match what the packaged bundle looks up, so a zh-Hans or zh-Hant user got English out of a build that carried the translations. (#1517)
- The change guard stops watching a Warp group folder that never existed. It stat'd a path Warp had not created on that machine, on every tick. WARP_DB_PATH is still honoured. (#1517)

## Internal

- Packaging no longer aborts on a checkout whose path contains a UUID. app/scripts/stage-cli.mjs resolved the CLI's production dependency closure by matching each npm ls --parseable line against the checkout's absolute <root>/node_modules/ prefix, and npm 11 and later redact UUID-shaped path segments to * in that output, so on CI runners and scratch worktrees under a UUID directory the match found nothing and packaging died with the misleading "is the root npm installed?". The top-level package name is now read by position (after the N-th /node_modules occurrence, N counted off the real root path, which the redaction cannot move) instead of by absolute-prefix match, so redacted, Windows-separated and nested-checkout shapes all resolve; a missing npm_execpath also fails with its own message instead of degrading into the empty-closure one. Fixes #1466. (#1473) Thanks @ozymandiashh.
- The localization catalog test can now see argument-order drift, and every multi-argument key spells its slots positionally.** The catalog comparison matched specifier lists, so a key whose placeholders are all %@ passed even when the Chinese value bound the arguments into the wrong slots, exactly the drift that shipped in three early-reset keys and was only caught by rendering real data bilingually. All 42 multi-argument keys in both tables now use positional specifiers (%1$@, %2$lld, …), the parity check compares slot to verb so Chinese word order stays free while each slot keeps its type, and a new test fails on any multi-argument key that is not positional. The source scanner also stopped being blind to three shapes that put copy on screen looking like machinery: a ternary (Text(flag ? "A" : "B")), a concatenation (.help(prefix + " suffix")), and a literal bound to a let and passed by name. Text(verbatim:) stays the explicit opt-out, and the four provider-name fallbacks the new rules surfaced in HeatmapSection now route through the catalog as verbatim entries. Fixes #1331. (#1435)
