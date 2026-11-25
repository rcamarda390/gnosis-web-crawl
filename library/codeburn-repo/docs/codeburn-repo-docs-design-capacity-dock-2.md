---
title: "Capacity Dock: Resting"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/capacity-dock.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Capacity Dock: Resting."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-capacity-dock.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-capacity-dock-3.md
---

# Capacity Dock

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/capacity-dock.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Capacity Dock: Resting.

## Resting

- The rail is 88 points thick with a 52-point quota ring at 100% size. Provider
  artwork is optically capped at 26 points, percentage type at 17 points, and
  each provider occupies an 84-point cell with 12 points between cells. The
  rail reserves 18 points at either end. This restores the visual presence of
  the icon and channel while retaining calm outer margins.
- The preferred provider is the user's explicit choice. If it is not selected,
  normalize the preference to the first selected provider. If no valid
  preference exists, prefer Codex, then Claude, then the first supported
  provider.
- A missing or disconnected quota is --, never 0%.
- The gauge reports one quota horizon: the weekly (else monthly) billing window
  by default, or the provider's short rolling window (5-hour, hourly, daily,
  session) when the user has switched it. The choice is stored per provider, so
  Claude can rest on its 5-hour window while Codex stays weekly, and a stored
  horizon the provider stops reporting falls back to the one it does report
  rather than blanking the gauge. Switching never changes the rail's size.
- Interactive provider cells remain at least 84 points along the provider axis,
  comfortably above the macOS 20-point minimum and 28-point default control
  targets. The detail hierarchy follows macOS text styles at 17, 12, 11, and
  10 points; connection remedies wrap instead of truncating.

## Expanded

- Hovering the resting rail expands after an 80 ms intent delay.
- Clicking toggles a pinned expanded state.
- Expanded content lists only the providers selected in Settings.
- Clicking a provider makes it the preferred/resting provider and keeps the
  rail expanded for that interaction.
- Clicking the provider that already rests in the rail switches its gauge to its
  other quota horizon when it reports two, and keeps the rail pinned; a provider
  with one window keeps the plain pin toggle. VoiceOver and keyboard users get
  the same switch as a named accessibility action on the provider cell. Escape
  and an outside click still unpin.
- Leaving both rail and detail bubble collapses after a forgiving 180 ms grace
  period unless pinned.
- An outside click or Escape unpins and collapses.
