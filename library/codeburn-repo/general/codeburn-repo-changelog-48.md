---
title: "Changelog: Internal"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Internal."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-47.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-49.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Internal.

## Internal

- A repeatable performance harness with baselines pinned to main. An isolated-HOME fixture generator and metric runner (npm run perf:all) measure wait-path latency through the same CLI and serve arguments the desktop app and menubar already use: cold session parse, incremental reparse, first and warm period switches, cold-start wait paths, refresh and view-switch proxies, and RSS after a cold load. Baselines for each are pinned in perf/BASELINES.md against a 28 MB synthetic fixture, no product hot path is touched, and the generator refuses to write under a real home. (#1173) Thanks @avs-io.
- Release builds are hermetic. The live LiteLLM update no longer runs as part of the release build path, the dashboard release build uses npm ci, and the reproducible-build contract is documented in CONTRIBUTING.md and pinned by tests. (#1236) Thanks @avs-io.
- The cache-refresh lock heartbeat writes atomically, ending a long-running JSON flake. The heartbeat rewrote the lock file in place, so a concurrent reader could see an empty or partial body and fail with Unexpected end of JSON input. It now writes the next body beside the lock and renames over it, which is atomic on POSIX and a replacing move on Windows; a refused replace skips the tick and cleans up, absorbed by the nine-heartbeat staleness window. A new regression test doing 400 plain reads against a 1 ms heartbeat fails on the old code every run and passes with the fix. (#1196)

## Internal (cont. 1)

- Real people and machines are scrubbed out of the test fixtures and docs. An audit of every commit since v0.9.23 found no credentials, hosts, customer data or committed logs, and five places where a real value stood in for an invented one: an absolute path into a private audit workspace and a personal detail in perf/README.md, a private product name as a fixture working directory, and the maintainer's OS username and two machine names inside tests that assert such strings are redacted. Every change is a rename, no assertion is weakened, and a device name that survived in codeburn-desktop-wireframes.html was caught in a follow-up. (#1250, #1253)
- Maintainer docs match the tree again. The provider registry gains the missing Codebuff, Mux, Open Design and Zed rows with new pages for Codebuff and Open Design derived from their parsers, Gemini and Antigravity point at their real test files, the architecture page's eager provider list and test inventory are corrected, the Gemini page's described parsing behaviour is corrected, and CONTRIBUTING.md stops hard-coding a test-case count that rots on every PR and names the commands that actually work as the full-suite gate. (#1221)
- Contributing rules for the full-suite gate, agent accountability and affiliation disclosure. Verification means the full suite on your branch against main with zero new failures, contributors answer posted review findings before opening more PRs and are accountable for what their agent submits, and a new-provider PR must disclose affiliation with the tool being added. (#1194)
- A budget test no longer fails on every branch when CI runs before noon UTC. It seeded the current month's spend at today 12:00 UTC, which is in the future for any run between 00:00 and 12:00, and future-dated rows never surface in the overview, so the budget line never rendered. It now seeds five minutes in the past, pinned to the month start on the 1st. (#1216) Thanks @MiguelMachado-dev.
