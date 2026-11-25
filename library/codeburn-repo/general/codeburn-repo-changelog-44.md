---
title: "Changelog: Added (Windows)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added (Windows)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-43.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-45.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (Windows).

## Added (Windows)

- Windows gets a Capacity Dock, the edge-docked quota rail the macOS menubar has. A second frameless, transparent, always-on-top window rests against a screen edge with one capacity ring per provider reporting available: true; hovering widens the same window into a detail panel listing every quota window per provider with its label, percent used, plan and reset countdown, and the glance bubble from the macOS dock is there too. The dock drags and snaps to any of the four edges, slides in and out from the edge, persists its placement, and has settings for scale, edge, shades and gauge shape. Data comes from codeburn quota --format json, refreshed every five minutes and on demand by double-clicking the rail; a CLI too old to have the quota subcommand shows a quiet "CLI update needed" line instead of an error storm. The tray menu gains a "Show Capacity Dock" checkbox, off by default and persisted to ~/.config/codeburn/windows-dock.json, and switching it off closes the window outright rather than leaving a hidden live view running. The desktop app bundles and installs the tray MSI, owns the Menu bar and Sidebar switches in its bottom-left corner, shows the tray's Menu bar and Capacity Dock settings when they are on, and lists Plugins as coming soon on Windows; the Store route ships the tray exe inside the AppX. A second launch of the tray app could also deadlock it during startup and leave every later launch, --quit included, stuck as a windowless process; the single-instance callback now defers to the event loop and the desktop app waits for a quit to finish before relaunching. Verified on a Windows 11 ARM64 VM with installed release builds; multi-monitor and mixed-DPI behaviour is unverified on that single-display machine. (#1228)

## Changed

- The Linux snap now asks for only the paths its parsers actually open, and one credential file moved off the automatic grant. $HOME/.claude/.credentials.json leaves the auto-connect ai-agent-session-logs plug and becomes its own read-only single-file claude-quota-credentials plug with no auto-connect requested, so the optional Claude plan and quota tile now needs snap connect codeburn:claude-quota-credentials once; it already degrades gracefully when the file is unreadable. ~/.config/github-copilot is removed entirely because it holds the Copilot OAuth credential files, so JetBrains Copilot sessions are not discovered under the snap, which docs/providers/copilot.md now says. GitHub.copilot-chat was capitalised and matched nothing on a case-sensitive filesystem; it is corrected to lowercase and joined by the Code - Insiders and VSCodium variants. Grants are narrowed to what is read (~/.cline/data to its tasks subdirectory, .omp/agent and .pi/agent to their sessions subdirectories so .pi/agent/auth.json is no longer covered, .cursor/ai-tracking to ai-code-tracking.db, the claude-dev, roo-cline and kilo-code global storage entries to their tasks subdirectories, and the Antigravity roots to the five directories the parser reads) and added where a parser reads a path that was never granted, including Cline sessions, the clawdbot, moltbot and moldbot agent directories, Cursor workspaceStorage, ~/.copilot/session-store.db, IBM Bob, lingtai and zerostack. app/scripts/snap-grants.test.ts enforces the shape, including that no credential path appears in the auto-connect plug. On the CI side, snapcraft upload exits non-zero whenever the store answers "will need manual review", which every personal-files snap gets, so the publish job now treats that answer as a successful upload while any other failure still fails. (#1195, #1223, #1224)
