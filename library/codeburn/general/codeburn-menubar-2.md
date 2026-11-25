---
title: "Menu Bar: Settings"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/menubar
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Menu Bar: Settings."
relates_to:
  - by-subject/codeburn/general/codeburn-menubar.md
---

# Menu Bar

> Source: https://codeburn.app/docs/menubar · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Menu Bar: Settings.

## Settings

Settings is a System Settings-style window: a fixed sidebar with native search, one pane per topic, provider rows that show which quota connections are live, and an About pane whose Updates row runs the update check. The window is resizable, goes fullscreen, titles itself after the pane you are on, and recenters if it would otherwise open off-screen.

## Updates

When a new version ships, the macOS menu bar app updates in one click and restarts. It updates the CLI the way you installed it, with Homebrew or npm, read from the CLI's real path. The release is signed and notarized, and updates are pinned to the CodeBurn team's signature. On Windows the tray offers Update, then Restart; a Microsoft Store install updates through the Store instead.

## Compact Mode

Shrink the menubar item to fit text, dropping decimals (e.g. $110 instead of $110.20):

```
defaults write org.agentseal.codeburn-menubar CodeBurnMenubarCompact -bool true
```

Relaunch the app to apply. To revert:

```
defaults delete org.agentseal.codeburn-menubar CodeBurnMenubarCompact
```

## Architecture

Native Swift and SwiftUI app. Lives in mac/ in the repo. The menubar keeps a resident codeburn serve process warm and talks to it for each refresh instead of spawning a fresh CLI process every time, falling back to a plaincodeburn status --format menubar-json spawn on cold start or if the resident process dies. The GNOME extension always shells out to the CLI directly. Neither shares code with the CLI, only depends on its JSON output contract.

## GNOME Extension

A GNOME Shell extension (gnome/) provides the same functionality on Linux. Targets GNOME Shell 45–50. Install via:

```
cd gnome && ./install.sh
```
