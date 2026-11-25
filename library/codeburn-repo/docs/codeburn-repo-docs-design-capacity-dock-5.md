---
title: "Capacity Dock: Visual contract (cont. 1)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/capacity-dock.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Capacity Dock: Visual contract (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-capacity-dock.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-capacity-dock-4.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-capacity-dock-6.md
---

# Capacity Dock

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/capacity-dock.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Capacity Dock: Visual contract (cont. 1).

## Visual contract (cont. 1)

  continuous reveal rather than rows appearing ahead of their container. Detail
  cards ease from the rail and fade in/out. Dragging,
  screen changes, and Reduce Motion cancel animation and apply one atomic frame,
  preventing ghosting or stale completion jitter.
- Percent values use the system SF family with tabular digits; the widget does
  not substitute a monospaced typeface.
- Rail and detail silhouettes use one continuous path each. Shadows must not
  fill or expose the transparent rectangular panel bounds.

## Settings contract

Add a Capacity Dock section to General Settings:

- Show Capacity Dock toggle.
- Resting provider menu, limited to selected providers.
- Size slider from 70% to 120%, defaulting to 85%.
- Appearance menu with Graphite and Liquid Glass.
- Claude profiles menu (Combined, default, or Separate rings), shown only
  when the CLI reports more than one Claude config directory. Separate rings
  draws one captioned ring per directory — rate limits are per account, so a
  work and a personal config directory each get their own windows, sessions and
  today totals. The provider set and the resting provider keep addressing the
  claude provider id; a Claude resting choice rests on the first ring. The
  CLI side of the contract is the top-level claudeProfiles array of
  codeburn quota --format json (one entry per config directory, providers[]
  unchanged) and the claudeConfigSourceId field on live sessions, which lets a
  profile ring claim only its own sessions.
- Early-reset notifications are a switch in the General Settings
  Notifications section, default on, stored under
  codeburn.quota.earlyResetNotificationsEnabled. With it off the system
  notification is withheld.
- A compact switch list containing only connected or usable stale providers.
  Provider connection and credential entry remains in the Providers section;
  General Settings never presents the entire 69-provider catalog as dock
  choices.
- Prevent an enabled dock from ending with zero selected providers. Selection
  persistence must tolerate removed/unknown identifiers and normalize them.

The controller observes preference changes and updates or closes panels
immediately. Turning the dock on must not cause a Keychain prompt. Background
refresh may silently discover selected providers from their own local sources;
any source-owned consent prompt is reserved for an explicit Connect action.

## Code boundaries

- CapacityDockPreferences: typed UserDefaults keys, supported providers, and
  normalization.
- CapacityDockPlacement: pure placement and normalized-offset calculations.
- CapacityDockController: AppKit panel lifecycle, event monitors, placement,
  and preference observation.
- CapacityDockView: SwiftUI rail and provider rows.
- CapacityDockDetailView: SwiftUI usage bubble.
- ProviderIcon: reusable icon lookup extracted from the Settings-only cache.
- ProviderConnectionCatalog: CodeBurn-owned provider and authentication
  inventory.
- CapacityDockProviderQuotaService: dispatch into native CodeBurn provider
  adapters without copying passive credentials.
- CapacityDockMotion: pure timing/easing plus edge-aware interpolation policy.
- EarlyQuotaReset: pure early-reset detection, the bounded notice window, and
  the local history summariser behind the hover card's caption.
- EarlyQuotaResetMonitor: per-provider baseline, announcement record and
  delivery through the existing UpdateNotifier.
- AppDelegate: create/start/stop the controller and include quota/preferences
  in the existing observation re-arm. It must not own dock rendering details.
