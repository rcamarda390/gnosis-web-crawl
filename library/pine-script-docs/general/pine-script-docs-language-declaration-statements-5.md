---
title: "Declaration statements: ​overlay​, ​scale​, and ​behind_chart​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​overlay​, ​scale​, and ​behind_chart​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-6.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​overlay​, ​scale​, and ​behind_chart​ (cont. 2).

## ​overlay​, ​scale​, and ​behind_chart​ (cont. 2)

The following example indicator plots an [RSI](https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/) as translucent, color-coded columns. The script displays the columns on the main chart pane because its declaration statement includes overlay = true. Additionally, the script adds a separate scale to the left side of the pane and scales its plotted values independently because the statement uses [scale.left](https://www.tradingview.com/pine-script-reference/v6/#const_scale.left) as the scale argument:

```
//@version=6
indicator("`scale` demo", overlay = true, scale = scale.left, format = format.percent)

//@variable The RSI of the `close` series with a length of 14.
float rsi = ta.rsi(close, 14)

// Plot the RSI as translucent columns. Use an orange color for values of 50 or greater, and blue for others.
plot(rsi, "RSI", rsi <= 50 ? color.new(color.orange, 70) : color.new(color.blue, 75), 2, plot.style_columns)
```

Note that:
- The script formats the plotted numbers and the values in the left-side scale as percentages because the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) statement includes the argument format = format.percent. See the [format and precision](by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md) section below to learn more.

The behind_chart parameter determines the visual order of the script’s plots and drawings relative to the main chart series. Specifying an argument for this parameter affects the script’s visuals only if the overlay argument is true, because the behavior does not apply to non-overlay scripts. If the behind_chart value is true (default), the script’s visuals appear behind the main series. If the value is false, they appear in front of the main series and can cover the chart’s bars.

## ​overlay​, ​scale​, and ​behind_chart​ (cont. 3)

NoteThe functions that create plots, background colors, and drawings include a force_overlay parameter. If a call to these functions specifies true as the force_overlay argument, its resulting visuals always appear over the main chart pane and use that pane’s scale, regardless of the overlay, behind_chart, and scale arguments in the script’s declaration statement. See the [overlay](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md) section of the [Visuals overview](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md) page to learn more about this feature.
