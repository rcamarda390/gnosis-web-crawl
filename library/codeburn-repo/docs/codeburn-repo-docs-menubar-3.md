---
title: "Menu bar, tray, and Capacity Dock: WSL"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/menubar.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Menu bar, tray, and Capacity Dock: WSL."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-menubar.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-menubar-2.md
---

# Menu bar, tray, and Capacity Dock

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/menubar.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Menu bar, tray, and Capacity Dock: WSL.

## WSL

Agents you run *inside* a WSL distro write their history to the distro's Linux home, not to your Windows user profile, so a Windows-only scan reports nothing for them. CodeBurn on Windows now also scans each WSL distro's home directories (\\wsl$\<distro>\home\* and \\wsl$\<distro>\root) for Claude Code (~/.claude) and Codex (~/.codex) history, merging what it finds with your Windows sessions. It is read-only, and the tray app inherits it — it reads everything through the CLI.

Only running distros are scanned by default: reaching into \\wsl$\<distro> boots a stopped distro, which CodeBurn will not do behind your back. Start the distro (or set CODEBURN_WSL=all) if you want the others included. Stopping a distro does not lose its numbers — an offline root is not a deleted transcript, so its usage keeps counting and comes straight back out of the cache when you start it again. When that home is reachable, an ordinary transcript actually deleted there is evicted normally instead of being mistaken for an offline root; Claude rows carrying PR attribution keep the existing historical-retention exception. codeburn doctor lists every root it probed, WSL ones included, and says so in one line when it probed none.

| Value | Behaviour |
| --- | --- |
| CODEBURN_WSL=running | Default. Scans running distros only. |
| CODEBURN_WSL=all | Scans every installed distro, starting stopped ones on first access. |
| CODEBURN_WSL=off | Disables WSL discovery and UNC access immediately; wsl.exe is never run. Historical usage already in CodeBurn's cache remains reportable and is reused if discovery is re-enabled. |

## Linux (GNOME)

Linux gets the same ambient view through a GNOME Shell extension (GNOME 45+): spend in the top panel, period switcher, compact mode, and daily budget alerts. It lives in [gnome/](https://github.com/getagentseal/codeburn/blob/HEAD/gnome/):

```bash
git clone https://github.com/getagentseal/codeburn && cd codeburn/gnome
./install.sh
gnome-extensions enable codeburn@codeburn.dev
```

See [gnome/README.md](https://github.com/getagentseal/codeburn/blob/HEAD/gnome/README.md) for settings and development notes. The Tauri tray app in windows/ also builds and runs on Linux, but it is experimental and unreleased there — the GNOME extension is the supported Linux surface.
