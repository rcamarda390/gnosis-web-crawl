---
title: "Changelog: Internal (cont. 1)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Internal (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-40.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-42.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Internal (cont. 1).

## Internal (cont. 1)

- Contribution rules and the pull request gate. Open pull requests per contributor are capped at five, a template-only description or an unreferenced large first-time change is closed by the gate, which accepts a short summary and counts only real issue references, and a UI pull request must carry before and after screenshots. The repository gained issue forms, a code of conduct, a support file, an editorconfig and a docs index, and Dependabot moved to monthly with two pull requests per package, majors excluded, now covering the Windows tray package and its Cargo crate. (#1367, #1368, #1369, #1371, #1379, #1381, #1418, #1437)
- CI runs on Node 24 and 26 as well as the 22 line, and the slow suites got measured limits. The cache-lock step failed 6 of the last 60 runs with no output for five minutes, while a passing run takes 12 to 18 seconds on every Node version; each attempt is capped at 90 seconds and retried once, with a warning whenever that happens. On windows-latest a single CLI spawn takes 1.4 to 12 seconds, so the four-spawn status snapshot test and the c6 parser suite get limits taken from those runs, each with its reason, and both test jobs print their ten slowest cases. (#1299, #1511)
- Five flaky or environment-dependent tests are fixed at the cause. A fresh cache-read seed could land outside the current UTC day, the ServeConnection cancellation tests raced under load, the Sessions drawer, TUI startup and dashboard Ctrl-C tests timed out instead of failing, and a project-filter test asserted an empty stderr that Node 24 and later fill with a deprecation warning. (#1298, #1344, #1345, #1432, #1477) Thanks @ozymandiashh.

## Internal (cont. 2)

- Swift tests stop writing the real menu bar's files. ServeConnection takes its pid file as a parameter, so a test run no longer shares ~/.cache/codeburn/menubar-serve.pid with a running menu bar, and the reaper only signals a record that is a serve --stdio command. Four test files never removed their UserDefaults suites and the rest removed the domain but left the plist behind, piling up thousands of files; one shared helper forgets a suite and deletes its file, and every test that makes a suite uses it. The real-Keychain round trip runs only behind an explicit environment variable. (#1511)
- The Windows tray app is on Tauri 2.11 on both the npm and the Rust side. (#1428)
- The star history chart is fetched live instead of being generated, and the workflow that refreshed it publishes a review branch rather than opening a pull request. (#1274, #1414) Thanks @avs-io.
