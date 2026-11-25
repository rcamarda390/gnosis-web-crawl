---
title: "To Pine Script® version 6: Timeframes must include a multiplier (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: Timeframes must include a multiplier (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-17.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: Timeframes must include a multiplier (cont. 1).

## Timeframes must include a multiplier (cont. 1)

```
//@version=6
indicator("`timeframe.period` multiplier - v6")

//@function Compares `timeframe.period` to passed `timeframeString` and outputs result in selected table cell.
compareTF(string timeframeString, table t, int row) =>
    bool tfComparison = timeframe.period == timeframeString
    // Format table cell text and determine cell color based on comparison result.
    string displayText = "`timeframe.period` == '" + timeframeString + "'? " + str.tostring(tfComparison)
    color cellColor = tfComparison ? color.rgb(76, 175, 79, 40) : color.rgb(255, 82, 82, 40)
    // Display `tfComparison` result.
    t.cell(0, row, displayText, bgcolor = cellColor, text_halign = text.align_left, text_size = size.large)

// Display the chart's timeframe information in a table.
if barstate.islastconfirmedhistory
    //@variable Table displaying chart timeframe information.
    var table t = table.new(position.middle_center, 1, 3, #FFEB3B99, border_color = color.black, border_width = 1)

    //@variable The text to display in the table, consisting of the chart timeframe and multiplier.
    string tfInfo = "Chart timeframe: " + timeframe.period
         + "\n Chart multiplier: " + str.tostring(timeframe.multiplier)

    t.cell(0, 0, tfInfo, text_halign = text.align_left, text_size = size.large)

    // Compare the current chart timeframe (daily chart) to timeframe strings with and without a multiplier.
    compareTF("D",  t, 1)
    compareTF("1D", t, 2)
```

Fix: In general, ensure that all timeframe strings include a multiplier. In this example, change the timeframe comparison “string” (timeframe.period == "D") to ensure the “string” literal includes a multiplier (timeframe.period == "1D").

## Lazy evaluation of conditions

The and and or conditions are now evaluated lazily rather than strictly.

An and condition is true if all of its arguments are true, which means that if the first argument is false, we can deduce that the whole condition is false, regardless of the value of the second argument. Conversely, an or condition is true when at least one of the arguments is true, so if the first argument is already true, then the whole condition is true, regardless of the second argument’s state.

Pine v5 evaluates all [bool](https://www.tradingview.com/pine-script-reference/v6/#type_bool) expressions except for the ?: [ternary operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) strictly, meaning the second part of a conditional expression is always evaluated, regardless of the value of the first argument.

Lazy evaluation can have consequences for script calculation. In the example below, we assign a value of true to the signal variable only when close > open and ta.rsi(close, 14) > 50. The [ta.rsi()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.rsi) function must be executed on every bar in order to calculate its result correctly. In v5, the function is called on every bar, even when close > open is not true, due to the strict bool evaluation, and therefore the function calculates correctly.

```
//@version=5
indicator("Evaluation test v5")

//@variable A signal flag. Is `true` if two conditions `close > open` and `ta.rsi(close, 14) > 50` are both `true`.
bool signal = false

if close > open and ta.rsi(close, 14) > 50
    signal := true

// Highlight background on bars where `signal` is `true`.
bgcolor(signal ? color.new(color.green, 90) : na)
```

In v6, [bool](https://www.tradingview.com/pine-script-reference/v6/#type_bool) expressions are evaluated lazily, which means the expression stops evaluating once it determines the overall condition’s result, even if there are other arguments remaining in the expression.
