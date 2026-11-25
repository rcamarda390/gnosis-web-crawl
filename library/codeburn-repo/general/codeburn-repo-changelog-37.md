---
title: "Changelog: Fixed (menubar) (cont. 1)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (menubar) (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-36.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-38.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (menubar) (cont. 1).

## Fixed (menubar) (cont. 1)

- The menubar second row's quota line now names the provider the flame is warning about. "Quota remaining" picked each provider's *headline* window (weekly, else monthly, and only then the busiest one), which is the Capacity Dock's billing horizon, not a warning: on a machine with Cursor's API window at 100% and Claude's 5-hour window at 18%, the row reported Monthly 9.5% and Weekly 5% and read as if nothing were near a limit. Each provider now contributes its worst window, per-model rows included, which is exactly what the menu-bar flame already tints by, so the two surfaces agree. A provider backing off after a failed fetch keeps its last-known window instead of dropping out, so the row no longer vanishes, resizing the status item, for the length of a retry, matching what the dock shows dimmed. The row is also capped at 24 characters, shortening a long provider name ("GitHub Copilot 12% left · 6d 3h") rather than letting the second line more than double the item's width, and the two-line title now carries a VoiceOver label that reads as one phrase instead of a string with a newline in it. With the setting off nothing changed: the snapshot that feeds the row is no longer even built on a refresh, and the title is the single-row composition it has always been. Fixes #1310. (#1311) Thanks @ozymandiashh.

## Fixed (menubar) (cont. 2)

- Every Copilot credential rung now follows its own GitHub host, not just the two read from files. #1286 taught hosts.json and apps.json to carry the host their token came from, but the rungs that carried none (COPILOT_GITHUB_TOKEN / GH_TOKEN / GITHUB_TOKEN, gh auth token, and a token pasted into Settings) were still sent to api.github.com, so a user whose only Copilot credential is a GitHub Enterprise Cloud login got a 401 and a terminal failure with no way out. The environment rung now reads GH_HOST from the same environment as the token; the gh rung resolves the host from gh's own hosts.yml (GH_CONFIG_DIR, then XDG_CONFIG_HOME/gh, then ~/.config/gh), picking it the way gh picks the host for gh auth token and without a second subprocess; and macOS Settings gains a GitHub host field next to the pasted token, defaulting to github.com and saved in the same Keychain record as the token so the two can never drift apart. Settings refuses a host no endpoint can be derived from at the field rather than storing it, the connection row no longer promises api.github.com before anything has been fetched, and every one of these new host sources is character-validated before a URL is built, so a crafted value such as evil.com?.ghe.com fails closed with no request instead of pointing the Authorization header at a host of its own choosing. codeburn quota is unchanged: it still reads only the editor-plugin files, which already carry their host. Fixes #1306. (#1313) Thanks @ozymandiashh.
