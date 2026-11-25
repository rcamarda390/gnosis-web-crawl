---
title: "Declaration statements: ​format​ and ​precision​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​format​ and ​precision​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-8.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​format​ and ​precision​ (cont. 2).

## ​format​ and ​precision​ (cont. 2)

The script inherits the same formatting settings as those defined for the main chart series, or the global formatting settings for another script if it accesses one of the script’s plots using a [source input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md). For example, the script uses price formatting when applied to a stock chart series, and percentage formatting when applied to a bond chart series.

NoteIf the declaration statement uses [format.inherit](https://www.tradingview.com/pine-script-reference/v6/#const_format.inherit) as the format argument, changing the script’s precision settings via the precision parameter or the “Precision” field in the script’s “Settings/Style” tab causes it to ignore the inherited format and instead use [format.price](https://www.tradingview.com/pine-script-reference/v6/#const_format.price) settings with the specified precision, even if the inherited format uses [format.volume](https://www.tradingview.com/pine-script-reference/v6/#const_format.volume) rules.

The example indicator below plots [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) values as color-coded columns, and it plots the average value over a specified number of bars as a line. The [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement includes [format.volume](https://www.tradingview.com/pine-script-reference/v6/#const_format.volume) as the format argument to apply the volume formatting rules described above to the script’s plots and scale. On our daily “NASDAQ:NFLX” chart, the current plotted values are in millions, so the script displays the numbers in an abbreviated format with “M” as the suffix:

## ​format​ and ​precision​ (cont. 3)

```
//@version=6
indicator("`format.volume` demo", format = format.volume)

//@variable The number of bars over which to calculate the average volume.
int lengthInput = input.int(14, "Average length", minval = 1)

//@variable A red color if `close < open`, and green otherwise. The color is 50% transparent if `volume <= volume[1]`.
color volColor = switch
    volume > volume[1] => close < open ? color.red : color.green
    => close < open ? color.new(color.red, 50) : color.new(color.green, 50)

// Plot volume as columns, and the average volume as a line.
// Both of these plots automatically format numbers using `format.volume` rules.
plot(volume, "Volume", volColor, style = plot.style_columns)
plot(ta.sma(volume, lengthInput), "Avg volume", color.blue, linewidth = 2)
```

Note that the plot*() functions also include format and precision parameters, which enable scripts to define specific formatting behaviors for each separate plot. By default, a plot automatically inherits the default format and precision settings defined by the declaration statement, as demonstrated by the previous example. However, if a plot*() call includes format or precision arguments, those arguments take precedence over the script’s default settings.

For example, in the script version below, we added the argument format = format.price to the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call for the average volume display. With this change, the script formats the average volume values using the rules defined by [format.price](https://www.tradingview.com/pine-script-reference/v6/#const_format.price), while the volume plot and the price scale both continue to use the default [format.volume](https://www.tradingview.com/pine-script-reference/v6/#const_format.volume) rules specified by the declaration statement:
