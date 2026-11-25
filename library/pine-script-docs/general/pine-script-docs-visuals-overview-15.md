---
title: "Overview: Fills"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: Fills."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-16.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: Fills.

## Fills

Scripts can use [fills](by-subject/pine-script-docs/general/pine-script-docs-visuals-fills.md) to set the background color of the space between a pair of [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) or [horizontal levels](by-subject/pine-script-docs/general/pine-script-docs-visuals-levels.md). The [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) function accepts both constant and dynamically-calculated colors. There is also a [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill-2) function overload that can create color gradient fills.

Fills between plots are commonly used in built-in indicators to visualize calculated channels or bands, like those used in the [Bollinger Bands](https://www.tradingview.com/support/solutions/43000501840-bollinger-bands-bb/) indicator, which signify the upper and lower standard deviations from its [SMA](https://www.tradingview.com/support/solutions/43000696841/) line:

Fills between horizontal levels are often used in built-in oscillators to highlight chart regions of interest or to differentiate between typical and outlier ranges. For example, the [Stochastic Momentum Index (SMI)](https://www.tradingview.com/support/solutions/43000707882-stochastic-momentum-index-smi/) indicator fills the background between horizontal levels that signify overbought and oversold boundaries, which can help easily identify signs of bullish or bearish trends beyond the filled regions:

The SMI indicator also uses the [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill-2) function’s color gradient overload to gradually color the space within the plot lines green or red as they enter the overbought or oversold zones respectively.

## Fills (cont. 1)

Other Pine visuals have their own dedicated fills, like [linefills](by-subject/pine-script-docs/general/pine-script-docs-visuals-fills.md) for setting the fill color between two [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), and built-in fill color arguments for drawing objects like [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) and [polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md). See the [Fills](by-subject/pine-script-docs/general/pine-script-docs-visuals-fills.md) page for more information about the different fill mechanisms available.

NoteA single [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) function call cannot color the space between a plot and a horizontal level. It can only color the region between either a pair of [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) or a pair of [horizontal levels](by-subject/pine-script-docs/general/pine-script-docs-visuals-levels.md).
