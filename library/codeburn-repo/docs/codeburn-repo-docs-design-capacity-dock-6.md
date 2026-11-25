---
title: "Capacity Dock: Verification and acceptance"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/capacity-dock.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Capacity Dock: Verification and acceptance."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-capacity-dock.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-capacity-dock-5.md
---

# Capacity Dock

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/capacity-dock.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Capacity Dock: Verification and acceptance.

## Verification and acceptance

Automated:

- Preference normalization, defaults, at-least-one selection, and preferred
  provider fallback.
- Placement on main/external/narrow screens, all four edge snaps, persisted
  floating state and offset clamping, horizontal top/bottom layout, and inward
  detail-card clamping.
- Headline selection chooses the most constrained known window and preserves
  unknown/disconnected states.
- Interaction state transitions for hover, pin, outside click, and delayed
  collapse, including drag suppression of hover transitions.
- Reference-scale rail metrics and the four mirrored surface-tension
  silhouettes' interactive paths.
- Existing Swift test suite passes.
- Provider catalog IDs, authentication methods, and adapter-support flags match
  CodeBurn's audited inventory.
- Authentication/configuration errors are terminal; service/network failures
  retain stale data and remain retryable.
- Debug and release SwiftPM builds pass.

Runtime:

- Launch a real .app bundle from the exact feature SHA.
- Confirm the existing status item and popover still work.
- Enable Capacity Dock in Settings and verify it appears in the upper-right
  notification-safe lane without activating CodeBurn.
- Verify one-provider rest, hover expansion, click pinning, provider selection,
  detail hover, outside-click collapse, dragging and detachment, persistence,
  every dock edge and orientation, multi-display clamping, Space/full-screen
  behavior, stale/unknown rendering, direct Connect, stationary edge anchoring,
  smooth reversible motion, and Reduce Motion.
- Capture the exact SHA, bundle path, process identity, and screenshots used for
  the user click-through handoff.

## Backlog sizing (not in this implementation)

- Pin multiple providers in the retracted rail — S/M (1–2 days). Keep the
  current single-provider rest as the default, add an unobtrusive engraved pin
  affordance to each provider, and define a bounded compact-state overflow rule
  so several pins do not recreate the fully expanded rail. Edge-aware ordering
  and keyboard/accessibility states are part of the work, not visual follow-ups.
- Choose the tracked quota window from the detail card — S/M (1–2 days).
  Persist a stable quota-window identifier per provider, make each row
  selectable, update the headline ring immediately, and fall back safely when a
  provider renames or removes a window.
- Pulse a ring while a provider is actively used — signal-dependent. The
  visual pulse is S (hours). Process-presence heuristics are also S but can only
  claim that an app is running. Reliable request activity through a CodeBurn
  wrapper/proxy is M (2–4 days). Arbitrary system-wide API-key activity is L/XL
  (roughly 1–2 weeks), permission-sensitive, and cannot be made fully reliable
  when unrelated tools communicate directly with providers.
- Show running Codex tasks in the Codex detail card — M/L. A prototype is
  about 2–4 days if a stable local task/session source is available; a robust
  background-fed list with running/waiting/completed states, click-to-open,
  bounded history, and compatibility handling is closer to one week.
