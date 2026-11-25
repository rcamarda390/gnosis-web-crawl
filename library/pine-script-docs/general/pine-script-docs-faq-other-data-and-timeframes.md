---
title: "Other data and timeframes"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other data and timeframes."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes-2.md
---

# Other data and timeframes

> Source: https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other data and timeframes.

## What kinds of data can I get from a higher timeframe?

Generally speaking, the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function can get the same kinds of data from another timeframe that is available on the chart timeframe. Scripts can retrieve built-in variables like [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume), and [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index).

The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function can also evaluate built-in or user-defined functions in the requested context (timeframe and symbol). For example, the following example script retrieves the [Average True Range](https://www.tradingview.com/support/solutions/43000501823-average-true-range-atr/) (ATR) value from the daily (1D) timeframe by passing the [ta.atr()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.atr) function as the expression argument.

```
//@version=6
indicator("HTF ATR")
float higherTfAtr = request.security(symbol = syminfo.tickerid, timeframe = "1D", expression = ta.atr(14))
plot(higherTfAtr)
```

NoticeWhile the above script executes on realtime bars, its requested data includes unconfirmed values from developing daily bars. Only the confirmed values for the closed bars and the latest value for the open bar remain available after the script reloads. To learn how to request non-repainting values from another context, see the [Avoiding repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page.

## Which ​request.*()​ function should I use for lower timeframes?

The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function is intended for accessing data at timeframes that are equal to or higher than the chart’s current timeframe. It is possible to retrieve lower-timeframe (LTF) data using this function. However, the function returns the value from only one LTF bar within the chart’s current bar (the last bar, by default).

If the script supplies the expression as a variable or simple calculation, directly or within a function, the data that [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) returns from a lower timeframe is generally of limited use (see the first script in [this section](by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes.md) for an example). It is possible, however, to construct a function that performs meaningful calculations on the LTF bars and then returns the result on the last bar. The following example script counts the number of LTF bars in a chart bar and returns this value on the last LTF bar. For simplicity, the timeframes are hardcoded to "1D" and "1W" and the script should therefore be run from a chart on the weekly timeframe.

```
//@version=6
indicator("Counting intrabars using `request.security()`")

// @function    Calculates the quantity of 1D bars in a week of trading.
// @returns     (int) The number of intrabars within the current weekly bar up to the current moment.
qtyIntrabars() =>
    var int count = 0
    count := timeframe.change("W") ? 1 : count + 1

int qtyIntrabars = request.security(syminfo.tickerid, "1D", qtyIntrabars())

plot(qtyIntrabars, "qtyIntrabars", style=plot.style_histogram)
```
