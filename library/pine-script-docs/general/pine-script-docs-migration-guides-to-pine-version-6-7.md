---
title: "To Pine Script® version 6: Unique parameters cannot be ​na​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: Unique parameters cannot be ​na​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-8.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: Unique parameters cannot be ​na​.

## Unique parameters cannot be ​na​

Some Pine Script function parameters expect values of unique types. For example, the style parameter of the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function expects a value of the “input plot_style” qualified type, which must be one of the constants in the plot.style_* group.

In v5, passing [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) to the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function’s style parameter simply plots a line using the default style plot.style_line, without raising an error.

In v6, parameters that expect unique types no longer accept [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values. Additionally, [conditional expressions](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) that return these unique types must be used in a form that cannot result in an [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value. For example, a [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch)-statement must have a default block, and an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if)-statement must have an else-block, because these conditional expressions can return [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) otherwise.

The following example script shows two code structures that work in v5 but raise errors in v6.

## Unique parameters cannot be ​na​ (cont. 1)

```
//@version=5
indicator("`na` and unique types demo v5")

//@variable User-selected "string" to determine type of plot used for `plot()` function's `style` argument.
string inputStyle = input.string("Area", "Plot style", options = ["Area", "Columns", "Histogram", "Stepline-diamond"])

// Initialize an `input plot_style` type variable based on user's selected `inputStyle`.
selectedPlotStyle = switch inputStyle
    "Area"             => plot.style_area
    "Columns"          => plot.style_columns
    "Histogram"        => plot.style_histogram
    "Stepline-diamond" => plot.style_stepline_diamond
// `switch` statement covers all `inputStyle` options, but does not include `default` block.
// Valid in v5. Invalid in v6 - `switch` statement must include a `default` block, otherwise raises error.

plot(close, "Source plot", color.blue, 2, style = selectedPlotStyle)

//@variable Toggle for the style of the line plotted at price "100".
inputHundredStyle = input.bool(true, " Use crosses style for '100-line'")

hundredLineStyle = if inputHundredStyle
    plot.style_cross
// Since there is no `else` block, setting `inputHundredStyle` to `false` makes this variable `na`.
// In v5, passing `na` to the `style` parameter makes the `plot()` function use its default style `plot.style_line`.
// In v6, this raises a compilation error because `style` cannot be `na`.

// Plot the "100-line" using the `hundredLineStyle` style constant.
plot(100, "100-line", color.orange, 4, style = hundredLineStyle)
```

Fix: Ensure that no [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value is passed to parameters that expect unique types, and that all conditional statements return a suitable non-[na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value.
