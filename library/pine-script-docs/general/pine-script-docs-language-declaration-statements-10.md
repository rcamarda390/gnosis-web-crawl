---
title: "Declaration statements: ​timeframe​ and ​timeframe_gaps​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​timeframe​ and ​timeframe_gaps​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-11.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​timeframe​ and ​timeframe_gaps​ (cont. 2).

## ​timeframe​ and ​timeframe_gaps​ (cont. 2)

```
//@version=6
indicator(
    "`timeframe` and `timeframe_gaps` demo",
    overlay = true, behind_chart = false,
    timeframe = "1D", timeframe_gaps = true // <- These arguments automatically add inputs to the "Settings/Inputs" tab.
)

//@variable The 14-bar average `close` value on the script's main timeframe ("1D" by default).
float avgClose = ta.sma(close, 14)

// Plot the `avgClose` series as "x-cross" shapes.
// By default, a new shape appears only on the last chart bar for each "1D" period. On other bars, the plot shows `na`.
plotshape(avgClose, "Avg close", shape.xcross, location.absolute, size = size.small)
```

Note that:
- If the specified timeframe is lower than or equal to the chart’s timeframe, the script plots an “x-cross” shape on every chart bar.
- An alternative way to achieve this script’s default result without using these parameters is to plot the value returned by the call request.security(syminfo.tickerid, "1D", ta.sma(close, 14), gaps = barmerge.gaps_on). Refer to the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page to learn more about request.*() functions.

## ​explicit_plot_zorder​

The explicit_plot_zorder parameter of the declaration statement determines the visual order in which the script’s [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md), [horizontal levels](by-subject/pine-script-docs/general/pine-script-docs-visuals-levels.md), and [fills](by-subject/pine-script-docs/general/pine-script-docs-visuals-fills.md) stack on the chart.

If the value is true, the script visually stacks plots, levels, and fills based on the order of the plot*(), [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline), and [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) function calls in the source code, where each written call’s output appears on top of the outputs from the calls that precede it. For example, if the code lists a [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) call after a [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call, the resulting fill appears on top of the plot. Likewise, if the code lists a [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call after an [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) call, the plot appears on top of the horizontal line.

If the value is false (default), the script visually stacks its plots, levels, and fills based on the order of those visuals in the [z-index](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), regardless of the order in which the function calls for each type of output occur in the code. Horizontal levels always appear on top of plots, and plots always appear on top of fills. However, visual outputs of the same type or group still stack on top of each other based on the order of their function calls. For example, if a script includes two calls to the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function, the second plot appears on top of the first.

## ​explicit_plot_zorder​ (cont. 1)

NoteThis parameter does not affect visuals created by the [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) function or [drawing objects](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). Background colors and drawings always stack on the chart in the order of the z-index, regardless of the explicit_plot_zorder argument in the script’s declaration statement.
