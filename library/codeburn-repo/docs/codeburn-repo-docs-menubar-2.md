---
title: "Menu bar, tray, and Capacity Dock: Windows"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/menubar.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Menu bar, tray, and Capacity Dock: Windows."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-menubar.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-menubar-3.md
---

# Menu bar, tray, and Capacity Dock

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/menubar.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Menu bar, tray, and Capacity Dock: Windows.

## Windows

The recommended install is the [Microsoft Store](https://apps.microsoft.com/detail/9P0R4ZL5XMB8) (Store ID 9P0R4ZL5XMB8), which ships the desktop app with the tray app inside it. Microsoft signs that package at submission, and the Store keeps it up to date, so the tray app leaves its own update checker switched off there.

Windows gets the same ambient view from the system tray, from the same one command:

```powershell
codeburn menubar
```

It downloads the .msi for your CLI version, verifies its sha256, runs it through msiexec /passive, and launches the tray app. Re-run with --force to reinstall; an already-installed matching version is just launched. You can also download the .msi yourself from the [latest Windows Menubar release](https://github.com/getagentseal/codeburn/releases/tag/windows-v0.9.25).

Today's spend sits in the tray as a number beside the flame icon (turn it off in Settings, and the tooltip always carries it). Click for the same popover the macOS app shows: agent tabs, period switcher, Trend, Forecast, Pulse, Stats and Plan insights, activity and model breakdowns, optimize findings, and CSV/JSON export. Settings covers launch at login, the tray number, theme, and currency. It refreshes every 60 seconds while the popover is open and every 2 minutes while it is closed.

Turn on Show Capacity Dock in the tray menu, or from the desktop app, for the same edge-docked quota rail the macOS menubar has: one ring per connected provider, hover for every quota window with its reset time, drag it to any screen edge. It is off by default and needs codeburn 0.9.24 or newer for codeburn quota. The hover card can keep its own appearance (Settings > General > Capacity Dock > Hover bubble).

## Windows (cont. 1)

With more than one Claude config directory configured (CLAUDE_CONFIG_DIRS or the claudeConfigDirs key in ~/.config/codeburn/config.json), Settings → General → Capacity Dock gains a Claude profiles row: Combined keeps the single Claude ring, Separate rings draws one captioned ring per directory — each with that account's own limit windows, running sessions and today totals, since rate limits are per account.

The desktop app installs and configures the tray companion from a card on its Plugins page, the way it does the macOS menu bar: Install, Update, Open, Settings, Quit and Uninstall, a Running dot with the installed version, and the Capacity Dock switch. codeburn menubar --uninstall removes it from the command line.

The tray app reads everything through the CLI, so install that first (npm install -g codeburn). It needs codeburn 0.9.9 or newer, and shows a setup screen with the install command until it finds one. Source and build instructions are in [windows/](https://github.com/getagentseal/codeburn/blob/HEAD/windows/) ([windows/DEVELOPMENT.md](https://github.com/getagentseal/codeburn/blob/HEAD/windows/DEVELOPMENT.md)).

The .msi under the windows-v* releases and the desktop setup .exe are a developer preview. Both are unsigned, so SmartScreen prompts on first run: click "More info", then "Run anyway". The preview builds also do not update themselves. The tray app still tells you when a newer version exists and links to the release; taking it means re-running codeburn menubar --force or downloading the new build yourself.
