---
title: "Plots: ​plot()​ parameters (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/plots
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Plots: ​plot()​ parameters (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-6.md
---

# Plots

> Source: https://www.tradingview.com/pine-script-docs/visuals/plots · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Plots: ​plot()​ parameters (cont. 4).

## ​plot()​ parameters (cont. 4)

Controls the number of bars on which the plot values are visible, counting backward from the last bar. Bars beyond the specified amount show [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values for this plot. It accepts an “input int” type argument, so it cannot be calculated dynamically.

display

Controls the locations where plot values appear, which include the script pane, status line, price scale, and Data Window. The default is [display.all](https://www.tradingview.com/pine-script-reference/v6/#const_display.all). This parameter supports addition and subtraction of display.* options, e.g., display.all - display.pane hides the pane visuals but displays the plot’s numeric results everywhere else, while display.status_line + display.data_window displays results only in those two locations.

When this parameter is set to [display.none](https://www.tradingview.com/pine-script-reference/v6/#const_display.none), the script calculates the plot values, but does not display them in the script pane, status line, or Data Window, and the hidden plot does not affect the scale of the script’s visual space. This display option can be useful for plots intended for use as external inputs for other scripts, or for plots used with the {{plot("[plot_title]")}} placeholder in [alertcondition](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) calls, e.g.:

```
//@version=6
indicator("")
r = ta.rsi(close, 14)
xUp = ta.crossover(r, 50)
plot(r, "RSI", display = display.none)
alertcondition(xUp, "xUp alert", message = 'RSI is bullish at: {{plot("RSI")}}')
```

format

## ​plot()​ parameters (cont. 5)

Specifies the numeric format used to represent plot values in the status line, Data Window, and price scale. It accepts one of the following values: [format.price](https://www.tradingview.com/pine-script-reference/v6/#const_format.price), [format.percent](https://www.tradingview.com/pine-script-reference/v6/#const_format.percent), or [format.volume](https://www.tradingview.com/pine-script-reference/v6/#const_format.volume).

By default, the plot uses the same format as the script’s [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement. If the plot and declaration use different formats, then the plot’s format argument takes precedence.

precision

Specifies the number of digits included after the decimal point for the plot’s numeric values. It accepts a positive integer argument from 0 to 16. This precision affects the results displayed in the status line, Data Window, and price scale.

By default, the plot uses the same precision as the script’s [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement. If the plot and declaration use different precisions, then the plot’s precision argument takes precedence.

The precision parameter does not affect plot results formatted using the [format.volume](https://www.tradingview.com/pine-script-reference/v6/#const_format.volume) argument, because the decimal precision rules of the volume formatting take precedence.

force_overlay

If true, the plotted results display on the main chart pane, even when the script occupies a separate pane. Optional. The default is false.

linestyle
