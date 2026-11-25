---
title: "Capacity Dock: Placement and window behavior"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/capacity-dock.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Capacity Dock: Placement and window behavior."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-capacity-dock.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-capacity-dock-3.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-capacity-dock-5.md
---

# Capacity Dock

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/capacity-dock.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Capacity Dock: Placement and window behavior.

## Placement and window behavior

- Use a narrowly-owned borderless, non-activating NSPanel for the rail and a
  separate non-activating panel for the detail bubble. SwiftUI owns display and
  interaction state; the AppKit controller owns panel lifecycle and placement.
- Use floating level, not status-bar level. The dock remains above ordinary app
  windows without outranking system notification banners.
- Join Spaces and behave as a full-screen auxiliary surface. Do not enter the
  Window menu or app switcher, become key, steal focus, or show a Dock icon.
- Default to the right edge and 156 points below the visible top edge. Attached
  left/right rails are flush with the physical side of the display; the top
  rail attaches immediately below the menu bar so it remains visible and easy
  to snap. Top/bottom rails present horizontally. Clamp detached rails and
  detail bubbles to the current screen's usable area.
- Dragging derives every frame from an immutable mouse-down frame and absolute
  AppKit screen coordinates. It never feeds the panel's moving coordinate space
  back into its own gesture, so the rail stays under the pointer without jitter
  or accumulated lag. Pulling away from the attached edge continuously retracts
  the flare until the panel becomes a conventional rounded floating widget.
  Releasing within the snap lane attaches to the nearest of all four edges. The
  last orientation is retained while floating, so reattachment does not cause
  gratuitous rotation.
- Persist normalized horizontal and vertical offsets so placement survives
  display-size changes. An explicit detached marker distinguishes floating from
  the fresh-install default of right-docked.
- Re-place on screen-parameter changes and wake.

## Visual contract

- Graphite-black rail and bubble, continuous sculpted corners, no rectangular
  panel shadow, and white primary text. A restrained top-left tonal lift makes
  the surfaces read as material without decorative blur or colored glass.
  Liquid Glass is an opt-in appearance using one coherent native material per
  surface, with legibility preserved by the system rather than stacked effects.
  Reduce Transparency substitutes the opaque graphite surface.
- Attached rails use a 44-point surface-tension shoulder at reference scale.
  The touched edge remains pixel-flush while its contact chord broadens inside
  the existing panel rectangle. The body flows into that contact with two
  continuous curves; it does not add off-screen panel length, fins, horns, or a
  background sliver. The same silhouette is mirrored for all four edges and
  retracts continuously into ordinary rounded corners during detachment.
- Every catalog provider resolves a packaged SVG. The set combines official
  marks, CC0 Simple Icons assets, and MIT-licensed provider vectors documented
  in THIRD_PARTY_NOTICES.md; existing CodeBurn PNGs remain compatibility
  fallbacks. Unknown future providers use CodeBurn's neutral generated sigil
  rather than an invented approximation of their trademark.
- Ring progress reads as a rounded neon tube filling a recessed channel: dark
  groove, 4-point identity-color fill, restrained bloom, rounded caps, and a
  fine specular highlight. Dangerous/terminal states gain a semantic warning
  treatment without replacing provider identity at normal utilization.
- Vertical rails grow and retract downward from a fixed top edge; horizontal
  rails grow along their provider axis without jumping away from their docked
  edge. A cancelable
  frame runner interpolates the panel frame and content together, so expansion
  never jumps upward. Additional rows fade and lift through the same progress
  value as the 520 ms expansion and 440 ms retraction, so the tray reads as one
