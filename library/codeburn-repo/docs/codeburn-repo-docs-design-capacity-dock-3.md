---
title: "Capacity Dock: Detail bubble"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/capacity-dock.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Capacity Dock: Detail bubble."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-capacity-dock.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-capacity-dock-2.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-capacity-dock-4.md
---

# Capacity Dock

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/capacity-dock.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Capacity Dock: Detail bubble.

## Detail bubble

- Hovering a provider reveals a graphite, rounded speech bubble on the inward
  side of the rail, with a broad curved neck aimed at the provider cell. A
  right-edge rail opens left, a left-edge rail opens right, and top/bottom rails
  open below/above respectively.
- The header is <Provider> Usage, with the provider glyph and optional plan.
- Each quota window shows its label, progress bar, percentage, and reset
  countdown. The most constrained available window supplies the ring value;
  this matches the reference's glance-first use and avoids understating a
  provider whose secondary window is closer to exhaustion.
- Under that, one line says whether the window lasts: Lasts until reset or
  Runs out in 2d 8h, and on windows of six hours or less, where a linear
  run-out ETA is not defensible off a single burst, the pace stage instead
  (On pace, 40% in deficit, 30% in reserve). It is the same whole-window
  projection the Plan tab's caption uses, computed against the window length
  the adapter reports — never a length inferred from the display label, which
  mislabels any provider that picks its label from the distance to the reset.
  It is silent early in a window, on an exhausted window, without a reset time,
  without a validated duration, and on data that is stale, disconnected or
  older than the ten-minute freshness horizon. The dock reserves its height
  whether or not a column has a caption, because the panel's frame is computed
  rather than fitted; the agent-tab quota hover card draws the same line under
  its bar, indented past the label column, and simply omits it when silent
  because that card is fitted.
- When a vendor resets one of the provider's windows before its scheduled time,
  a band under the header says so (Weekly limit reset 18h early) for twelve
  hours after the reset was seen. It is a notice like the staleness line, with
  the same inset, padding, divider and reserved height, and it can sit alongside

## Detail bubble (cont. 1)

  it. Detection rides the existing refresh lifecycle and adds no polling: two
  signals, a reset time that jumps to a new cycle while the stored one still had
  time to run, and usage emptying while the reset time stands still, coalesced so
  one goodwill reset is one notice and one notification. It stays silent on a
  normal scheduled reset, a plan change, clock or timestamp skew, a window that
  appears or disappears between fetches, a window's first observation, and a
  provider reconnecting after a terminal failure or a fresh bootstrap.
- Stale or retrying data remains visible and is labeled/dimmed. A terminal
  authentication/configuration failure provides a Connect/Reconnect action in
  the bubble itself. Network, rate-limit, parse, and provider outages remain
  retryable and do not masquerade as a disconnected account. Unknown data
  remains unknown.
- The bubble must not make the transparent space between the bubble and rail
  intercept clicks in other applications.
