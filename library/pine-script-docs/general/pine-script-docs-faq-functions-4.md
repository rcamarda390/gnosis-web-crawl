---
title: "Functions: How can I calculate using pips?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Functions: How can I calculate using pips?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-functions-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-functions-5.md
---

# Functions

> Source: https://www.tradingview.com/pine-script-docs/faq/functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Functions: How can I calculate using pips?.

## How can I calculate using pips?

You can use the custom function calcBaseUnit() in the following example script to retrieve the expected pip value for Forex symbols, or the minimum tick size for other symbols:

```
//@version=6
indicator("Pip calculation example")

// @function            Calculates the chart symbol's base unit of change in asset prices.
// @returns             (float) A ticks or pips value of base units of change.
calcBaseUnit() =>
    bool isForexSymbol = syminfo.type         == "forex"
    bool isYenQuote    = syminfo.currency     == "JPY"
    bool isYenBase     = syminfo.basecurrency == "JPY"
    float result = isForexSymbol ? isYenQuote ? 0.01 : isYenBase ? 0.00001 : 0.0001 : syminfo.mintick

// Call the function and plot the result in a label
var label baseUnitLabel = na
if barstate.islast
    baseUnitLabel := label.new(x=bar_index + 1, y=open, text="Base Unit: " + str.tostring(calcBaseUnit(), "#.######"),
      style=label.style_label_left, color=color.new(color.blue, 0), textcolor=color.white)
    label.delete(baseUnitLabel[1])
```

NoteThis function might not address all potential scenarios. Therefore, we recommend confirming this function’s results with the pip values shown by your broker.

## How do I calculate averages?

The method of calculating averages depends on the type of values to average.

Distinct variables

To find the average of a small number of discrete variables, use the function [math.avg()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.avg). Simply pass each of the variables as an argument to this function.

Bar prices

To find the average price of a single bar, use the built-in variables [hl2](https://www.tradingview.com/pine-script-reference/v6/#var_hl2), [hlc3](https://www.tradingview.com/pine-script-reference/v6/#var_hlc3), and [ohlc4](https://www.tradingview.com/pine-script-reference/v6/#var_ohlc4).

Series values

To compute the average of the last n values in a series, use the function [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.sma).

Custom datasets

To average a custom set of values, organize them into an [array](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) and use [array.avg()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.avg). For complex datasets, programmers can use the [matrix.avg()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.avg) function to average the contents of a matrix. For a deeper understanding of averaging custom datasets, refer to this [conditional averages](https://www.tradingview.com/script/9l0ZpuQU-ConditionalAverages/) publication.
