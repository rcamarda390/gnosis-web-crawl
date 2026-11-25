---
title: "Capacity Dock"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/capacity-dock.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Capacity Dock."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-capacity-dock-2.md
---

# Capacity Dock

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/capacity-dock.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Capacity Dock.

Status: implementation specification

Epic: Quota Intelligence (#725)

## Product decision

Capacity Dock is an optional, always-available quota surface for the native
CodeBurn menu utility. The resting surface shows one preferred provider. Hover
or click expands the rail to the providers the user selected in Settings, and
hovering a provider opens an inward-facing usage bubble. The visual target is the
compact black provider rail and speech-bubble detail card in the supplied
reference image.

This interaction is preferable to an always-expanded N-provider rail. It keeps
the screen cost proportional to the user's primary provider while preserving
one-move access to the selected comparison set.

## Scope

V1 includes:

- A rail that can attach to any screen edge or detach into a floating widget,
  disabled by default for existing installs. Left/right use a vertical layout;
  top/bottom use a horizontal layout.
- One preferred provider in the resting state.
- A Settings toggle to show or hide the dock.
- A Settings picker for the resting provider.
- A compact provider picker containing only providers for which CodeBurn has a
  connected or usable stale source. CodeBurn owns the 69-provider connection
  catalog and its authentication metadata.
- Hover expansion, click-to-pin expansion, and outside-click dismissal.
- A provider usage bubble with quota windows, progress, percent used, reset
  timing, plan, connection state, and supported footer facts.
- Reuse of the six native AppStore.quotaSummary(for:) adapters plus
  CodeBurn-owned adapters for newly supported providers. Catalog entries without
  a native adapter remain discoverable in Settings but never claim a live
  connection. Generic providers ride the existing quota cadence rather than
  creating another refresh timer.
- Source-first connection: existing provider app, CLI, OAuth, browser session,
  environment, and localhost credentials are discovered in place. CodeBurn
  persists only overrides the user explicitly enters and saves.
- Persisted horizontal and vertical placement after dragging, including the
  selected dock edge and a genuinely detached state.
- A live size control in General Settings, persisted from 70% to 120%. The
  default is a compact 85% so the resting surface stays peripheral.
- A persisted appearance choice. Graphite remains the default; Liquid Glass is
  optional and uses the native macOS 26 material when available, with a
  restrained material fallback on older supported systems.
- VoiceOver labels and reduced-motion-compatible transitions.

V1 does not include:

## Scope (cont. 1)

- Cross-device quota aggregation.
- A replacement for the existing menu bar popover or provider tabs.
- Reordering providers in Settings. Selected providers use the audited
  CodeBurn catalog order.
- Notification-window introspection. The default lane avoids the normal banner
  zone and notifications remain above the dock; the user can drag the rail if
  their notification stack is unusually tall.
