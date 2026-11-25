---
title: "Release notes: October 2026 (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: October 2026 (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-3.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: October 2026 (cont. 1).

## October 2026 (cont. 1)

```
//@version=6
indicator("Improved input alignment demo", overlay = true)

// ───── Pivots ─────
const string GRP_PIVOTS = "Pivots"

bool   showPivotsInput      = input.bool(true, "Show Pivots", inline = "pivots", group = GRP_PIVOTS)
string pivotsStyleInput     = input.string("Solid", "", options = ["Solid", "Dashed", "Dotted"], inline = "pivots", group = GRP_PIVOTS)
int    pivotsWidthInput     = input.int(1, "", minval = 1, maxval = 4, inline = "pivots", group = GRP_PIVOTS)

bool   showMidpointsInput   = input.bool(false, "Midpoints", inline = "mid", group = GRP_PIVOTS)
string midpointsStyleInput  = input.string("Dotted", "", options = ["Solid", "Dashed", "Dotted"], inline = "mid", group = GRP_PIVOTS)
int    midpointsWidthInput  = input.int(1, "", minval = 1, maxval = 4, inline = "mid", group = GRP_PIVOTS)

bool   showLabelsInput      = input.bool(true, "Pivot Labels", inline = "labels", group = GRP_PIVOTS)
string labelsSideInput      = input.string("Right", "", options = ["Left", "Right"], inline = "labels", group = GRP_PIVOTS, tooltip = "Shows the name of each pivot level on the chosen side of the line.")

bool   alertBrokenInput     = input.bool(true, "Alert Broken Pivots", group = GRP_PIVOTS, tooltip = "Triggers an alert when price breaks through a pivot level.")

string extendPivotsInput    = input.string("Until Mitigated", "Extend Pivots...", options = ["Until Mitigated", "To Session End", "Indefinitely"], group = GRP_PIVOTS)
string fromSessionsInput    = input.string("Most Recent", "...From Which Sessions", options = ["Most Recent", "All"], group = GRP_PIVOTS, tooltip = "Selects which sessions' pivots are extended.")

// ───── Range Data & Levels ─────
const string GRP_RANGE = "Range Data & Levels"

bool   showTableInput       = input.bool(true, "Show Data Table", inline = "table", group = GRP_RANGE)
string tablePositionInput   = input.string("Top Right", "", options = ["Top Left", "Top Center", "Top Right", "Middle Left", "Middle Center", "Middle Right", "Bottom Left", "Bottom Center", "Bottom Right"], inline = "table", group = GRP_RANGE)
string tableSizeInput       = input.string("Small", "", options = ["Tiny", "Small", "Normal", "Large"], inline = "table", group = GRP_RANGE, tooltip = "Position and text size of the data table.")

bool   pivotStatsInput      = input.bool(true, "Pivot Stats", inline = "stats", group = GRP_RANGE)
bool   rangeLevelStatsInput = input.bool(true, "Range Level Stats", inline = "stats", group = GRP_RANGE)
bool   dwmStatsInput        = input.bool(true, "D/W/M Stats", inline = "stats", group = GRP_RANGE, tooltip = "Selects which sections are shown in the data table.")

int    dataLookbackInput    = input.int(20, "Data Lookback", minval = 1, group = GRP_RANGE, tooltip = "Number of past sessions used to calculate range statistics.")
string rangeMeasureInput    = input.string("Average", "Range Measurement", options = ["Average", "Median"], group = GRP_RANGE, tooltip = "How the typical session range is calculated.")

plot(na)
```
