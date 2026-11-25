---
title: "Indicators"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/indicators
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Indicators."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-indicators-2.md
---

# Indicators

> Source: https://www.tradingview.com/pine-script-docs/faq/indicators · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Indicators.

## Can I create an indicator that plots like the built-in Volume or Volume Profile indicators?

The [Volume](https://www.tradingview.com/scripts/volumestudies/?script_type=indicators&solution=43000591617) and [Visible Range Volume Profile](https://www.tradingview.com/scripts/volumestudies/?script_type=indicators&solution=43000703076) indicators (along with some other built-in indicators) are written in Java. They display data on the main chart pane in a unique way:
- The bars are anchored to the bottom or right edge of the chart, not to an absolute x or y value.
- The length of the bars is a relative percentage of the available space and is not an absolute price or number of bars.
- The length of the bars adjusts automatically according to the data from the range of bars that are visible on the chart. The lengths of the bars are normalized so as never to appear too small or too large.
- The width of the bars adjusts automatically to fit the visible space.

It is difficult for Pine Script® indicators to plot values in the same way.

Limitations of plot.style_columns

If [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume), or another series, plotted as columns, it is anchored to the bottom of the chart, and the width and length of the bars can adjust dynamically. However, the tops of the bars are defined by absolute price values. This means that it is not possible for the series to be plotted on the main chart without distorting the price scale. Also, plots must be defined during processing of the bar they are plotted on, and cannot be plotted retroactively.

Limitations of drawings

## Can I create an indicator that plots like the built-in Volume or Volume Profile indicators? (cont. 1)

Drawing objects such as [lines and boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) are anchored to an absolute price scale, not to the edge of the chart. Drawing objects do not adjust their length automatically. Lines do not adjust their width automatically. Although boxes can be drawn exactly one bar wide, and so adjust their width automatically, they cannot be drawn so as to fit exactly in one bar; they always draw from the middle of one bar to the middle of another.

The following example script demonstrates some techniques for approximating the way that the built-in [Volume](https://www.tradingview.com/scripts/volumestudies/?script_type=indicators&solution=43000591617) indicator displays.
- We use the [chart.right_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.right_visible_bar_time) and [chart.left_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.left_visible_bar_time) built-in variables, through the PineCoders’ [VisibleChart library](https://www.tradingview.com/script/j7vCseM2-VisibleChart/), to define the bars that are visible. Then we calculate the highest and lowest price, and the highest [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume), for that period.
- We plot lines retroactively, after the visible window and all related values are known.
- We anchor the lines below the lowest visible price, so that it looks as if they are anchored to the bottom edge of the chart.
- We scale the length of all the [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) bars so that the longest bar in the set is approximately 30% of the screen height, similar to the built-in [Volume](https://www.tradingview.com/scripts/volumestudies/?script_type=indicators&solution=43000591617) indicator.
- We adjust the width of the lines depending on how many bars are visible.

## Can I create an indicator that plots like the built-in Volume or Volume Profile indicators? (cont. 2)

TipThe bottom margin of the chart must be set to zero in order for the lines to start from the bottom edge of the chart. To set the margin, right-click the chart background and click “Settings…” then “Canvas”, and set the “Bottom” margin in the “Margins” section. To preserve the same space at the bottom of the chart, add a bottom margin in the script settings.
