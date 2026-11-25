---
title: "Profiling and optimization: Minimizing ​request.*()​ calls"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Minimizing ​request.*()​ calls."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-22.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-24.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Minimizing ​request.*()​ calls.

## Minimizing ​request.*()​ calls

The built-in functions in the request.*() namespace allow scripts to retrieve data from [other contexts](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md). While these functions provide utility in many applications, it's important to consider that each call to these functions can have a significant impact on a script's resource usage.

A single script can contain up to 40 unique calls to the request.*() family of functions, or up to 64 if the user has the [Ultimate plan](https://www.tradingview.com/pricing/). However, we recommend programmers aim to keep their scripts’ request.*() calls far below this limit to keep the performance impact of their data requests as low as possible.

When a script requests the values of several expressions from the same context with multiple [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) or [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) calls, one effective way to optimize such requests is to condense them into a single request.*() call that uses a [tuple](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) as its expression argument. This optimization not only helps improve the runtime of the requests; it also helps reduce the script's memory usage and compiled size.

As a simple example, the following script requests nine [ta.percentrank()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.percentrank) values with different lengths from a specified symbol using nine separate calls to [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security). It then [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) all nine requested values on the chart to utilize them in the outputs:

## Minimizing ​request.*()​ calls (cont. 1)

```
//@version=6
indicator("Minimizing `request.*()` calls demo")

//@variable The symbol to request data from.
string symbolInput = input.symbol("BINANCE:BTCUSDT", "Symbol")

// Request 9 `ta.percentrank()` values from the `symbolInput` context using 9 `request.security()` calls.
float reqRank1 = request.security(symbolInput, timeframe.period, ta.percentrank(close, 10))
float reqRank2 = request.security(symbolInput, timeframe.period, ta.percentrank(close, 20))
float reqRank3 = request.security(symbolInput, timeframe.period, ta.percentrank(close, 30))
float reqRank4 = request.security(symbolInput, timeframe.period, ta.percentrank(close, 40))
float reqRank5 = request.security(symbolInput, timeframe.period, ta.percentrank(close, 50))
float reqRank6 = request.security(symbolInput, timeframe.period, ta.percentrank(close, 60))
float reqRank7 = request.security(symbolInput, timeframe.period, ta.percentrank(close, 70))
float reqRank8 = request.security(symbolInput, timeframe.period, ta.percentrank(close, 80))
float reqRank9 = request.security(symbolInput, timeframe.period, ta.percentrank(close, 90))

// Plot the `reqRank*` values.
plot(reqRank1)
plot(reqRank2)
plot(reqRank3)
plot(reqRank4)
plot(reqRank5)
plot(reqRank6)
plot(reqRank7)
plot(reqRank8)
plot(reqRank9)
```

The results from [profiling the script](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) show that it took the script 340.8 milliseconds to complete its requests and plot the values in this run:

Since all the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) calls request data from the same context, we can optimize the code's resource usage by merging all of them into a single [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call that uses a [tuple](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) as its expression argument:
