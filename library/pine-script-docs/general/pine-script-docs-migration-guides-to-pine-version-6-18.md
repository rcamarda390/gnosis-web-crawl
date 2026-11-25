---
title: "To Pine Script® version 6: No series ​offset​ values"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: No series ​offset​ values."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-19.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: No series ​offset​ values.

## No series ​offset​ values

The offset parameter can no longer accept “series” values

In Pine v5, the offset parameter in [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) and similar functions can accept “series int” arguments. However, passing a “series” argument raises a compiler warning, and the behavior is incorrect: only the last calculated offset is used on the whole chart, regardless of its previous values.

For example, this script uses bar_index / 2 as a “series” offset argument while plotting the high points of each bar’s body. Because the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function uses only the last offset value, the plot appears offset by 10 bars here for the entire “GOOGL” 12M chart (since the chart’s last bar_index is 20 here):

```
//@version=5
indicator("`offset` parameter demo", overlay = true)

//@variable `series int` value. Used as `offset` parameter value in `plot()`.
int seriesOffset = bar_index / 2
// In v5, a `series` type `offset` value is valid, but only the last calculated value is used.
plot(math.max(close, open),"", color.orange, 4, plot.style_stepline, offset = seriesOffset)
```

In v6, the offset parameter accepts an argument qualified as “simple” or weaker. The value used must be the same on every bar.

Remember that the Pine Script [qualifiers](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) hierarchy means that a parameter expecting a “[simple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md)” value can also accept values qualified as “[input](https://www.tradingview.com/pine-script-reference/v6/#type_input)” or “[const](https://www.tradingview.com/pine-script-reference/v6/#type_const)”. However, passing a “series” argument triggers a compilation error.

Fix: Change any “series” values passed to offset to “simple” values.

## Minimum ​linewidth​ is 1

In v5, the linewidth parameter of the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) and [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) functions can accept a value smaller than 1, although the width on the chart will still appear as 1 for these drawings:

```
//@version=5
indicator("Linewidth demo")

//@variable User-input width for a line. Default value set to 0, with no minimum limit.
int userWidth = input.int(0, "Linewidth")

// Valid in v5, but line widths on chart all appear as `linewidth=1`. Not valid in v6.
plot(close,      "LW 1",   linewidth = 1)
plot(close + 5,  "LW 0",   linewidth = userWidth)
plot(close + 10, "LW -5",  linewidth = -5)
hline(240, "hline", color.maroon, linewidth = -3)
```

In v6, the linewidth argument must be 1 or greater. Passing a smaller value causes a compilation error.

Fix: Replace any linewidth argument that is smaller than 1 to ensure all width values are at least 1.

```
//@version=6
indicator("Linewidth demo")

//@variable User-input width for a line. Default value set to 2, with minimum value set to 1.
int userWidth = input.int(2, "Linewidth", minval = 1)

// In v6, all line widths must be at least 1 or greater.
plot(close,      "LW 1",   linewidth = 1)
plot(close + 5,  "LW 2",   linewidth = userWidth)
plot(close + 10, "LW 5",   linewidth = 5)
hline(240, "hline", color.maroon, linewidth = 3)
```
