---
title: "Plots: Introduction (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/plots
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Plots: Introduction (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-3.md
---

# Plots

> Source: https://www.tradingview.com/pine-script-docs/visuals/plots · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Plots: Introduction (cont. 3).

## Introduction (cont. 3)

Note that:
- We are plotting normal [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) values as wide columns above the zero line (see the style = plot.style_columns in our [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call).
- Before plotting the columns we calculate our volumeColor by using the values of the barUp and barDn boolean variables. They become respectively true when the current bar’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) is higher/lower than the previous one. Note that the “Volume” built-in does not use the same condition; it identifies an up bar with close > open. We use the GREEN_LIGHTER and PINK_LIGHTER colors for the volume columns.
- Because the first [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call plots columns, we do not use the linewidth parameter, as it has no effect on columns.
- Our script’s second plot is the change in volume, which we calculate using ta.change(volume). This value is plotted as a histogram, for which the linewidth parameter controls the width of the column. We make this width 12 so that histogram elements are thinner than the columns of the first plot. Positive/negative volumeChange values plot above/below the zero line; no manipulation is required to achieve this effect.
- Before plotting the histogram of volumeChange values, we calculate its color value, which can be one of four different colors. We use the bright GREEN or PINK colors when the bar is up/down and the volume has increased since the last bar (volumeChange > 0). Because volumeChange is positive in this case, the histogram’s element is plotted above the zero line. We use the bright GREEN_LIGHT or PINK_LIGHT colors when the bar is up/down and the volume has not increased since the last bar. Because volumeChange is negative in this case, the histogram’s element is plotted below the zero line.

## Introduction (cont. 4)

- Finally, we plot a zero line. As an alternative, using hline(0) achieves the same effect.
- We use format = format.volume in our [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) call so that large values displayed for this script are abbreviated like those of the built-in “Volume” indicator.

A [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call must always be in the script’s global scope, i.e., at the beginning of a non-indented line. Scripts cannot call the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function from the indented (local) blocks of [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) or conditional structures like [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) blocks, [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loops, etc. Calls to [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) can, however, be designed to plot conditionally in two ways, which we cover in the [Plotting conditionally](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) section of this page.

If the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call includes force_overlay = true, the result always displays on the main chart pane, even if the script is running in a separate pane. Otherwise, the script displays the plot in the same pane in which it runs. By contrast, scripts can only [color bars](by-subject/pine-script-docs/general/pine-script-docs-visuals-bar-coloring.md) in the main chart pane, regardless of where they run.
