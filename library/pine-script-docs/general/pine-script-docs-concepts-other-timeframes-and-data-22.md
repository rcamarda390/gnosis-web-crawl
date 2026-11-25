---
title: "Other timeframes and data: Requestable data (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Requestable data (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-21.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-23.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Requestable data (cont. 5).

## Requestable data (cont. 5)

```
//@version=6
indicator("Requesting calculated variables demo", "Price return correlation")

//@variable The symbol to compare to the chart symbol.
string symbol = input.symbol("SPY", "Symbol to compare")
//@variable The number of bars in the calculation window.
int length = input.int(60, "Length", 1)

//@variable The close-to-close price return.
float priceReturn = (close - close[1]) / close[1]
//@variable The close-to-close price return calculated on another `symbol`.
float requestedReturn = request.security(symbol, timeframe.period, priceReturn)

//@variable The correlation between the `priceReturn` and `requestedReturn` over `length` bars.
float correlation = ta.correlation(priceReturn, requestedReturn, length)
//@variable The color of the correlation plot.
color plotColor = color.from_gradient(correlation, -1, 1, color.purple, color.orange)

// Plot the correlation value.
plot(correlation, "Correlation", plotColor, style = plot.style_area)
```

Note that:
- The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call executes the same calculation used in the priceReturn declaration, but the request’s calculation operates on the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values from the specified symbol’s data.
- The script uses the [color.from_gradient()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.from_gradient) function to calculate the color for the plot of the correlation series on each bar. See [this section](by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md) of the [Colors](by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md) page to learn more about color gradients.

## Requestable data (cont. 6)

When using a variable as the expression argument of a request.*() call, it’s important to note that the function only duplicates code that affects the variable before the call. It cannot copy any subsequent code following the call. Consequently, if the script reassigns the variable or modifies its referenced data after calling [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security), the code evaluated on the requested data does not include those additional operations.

For example, the following script declares a counter variable and calls [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to evaluate the variable from the same context as the chart. After the call, the script increments the counter value by one with the addition assignment operator ([+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=)), then uses plots and [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) to display the counter and requestedCounter values for comparison.

As shown below, the plots and logs of the two variables display different values. The requestedCounter variable has a consistent value of 0 because the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call evaluates only the initial variable declaration. The request cannot evaluate the addition assignment operation because the script includes that code after the function call:
