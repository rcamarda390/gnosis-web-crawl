---
title: "Profiling and optimization: Minimizing ​request.*()​ calls (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Minimizing ​request.*()​ calls (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-23.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-25.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Minimizing ​request.*()​ calls (cont. 2).

## Minimizing ​request.*()​ calls (cont. 2)

```
//@version=6
indicator("Minimizing `request.*()` calls demo")

//@variable The symbol to request data from.
string symbolInput = input.symbol("BINANCE:BTCUSDT", "Symbol")

// Request 9 `ta.percentrank()` values from the `symbolInput` context using a single `request.security()` call.
[reqRank1, reqRank2, reqRank3, reqRank4, reqRank5, reqRank6, reqRank7, reqRank8, reqRank9] =
 request.security(
     symbolInput, timeframe.period, [
             ta.percentrank(close, 10), ta.percentrank(close, 20), ta.percentrank(close, 30),
             ta.percentrank(close, 40), ta.percentrank(close, 50), ta.percentrank(close, 60),
             ta.percentrank(close, 70), ta.percentrank(close, 80), ta.percentrank(close, 90)
         ]
 )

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

As we see below, the [profiled results](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) from running this version of the script show that it took 228.3 milliseconds this time, a decent improvement over the previous run:

## Minimizing ​request.*()​ calls (cont. 3)

Note that:
- The computational resources available to a script fluctuate over time. As such, it's typically a good idea to profile a script [multiple times](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) to help solidify performance conclusions.
- Another way to request multiple values from the same context with a single request.*() call is to pass an [object](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) of a [user-defined type (UDT)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) as the expression argument. See [this section](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page to learn more about requesting [UDTs](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).
- Programmers can also reduce the total runtime of a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security), [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf), or [request.seed()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.seed) call by passing an argument to the function's calc_bars_count parameter, which restricts the number of historical data points it can access from a context and execute required calculations on. In general, if calls to these request.*() functions retrieve more historical data than what a script needs, limiting the requests with calc_bars_count can help improve the script's performance.

## Avoiding redrawing

Pine Script's [drawing types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) allow scripts to draw custom visuals on a chart that one cannot achieve through other outputs such as [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md). While these types provide greater visual flexibility, they also have a higher runtime and memory cost, especially when a script unnecessarily recreates drawings instead of directly updating their properties to change their appearance.

Most [drawing types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), excluding [polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), feature built-in setter functions in their namespaces that allow scripts to modify a drawing without deleting and recreating it. Utilizing these setters is typically less computationally expensive than creating a new drawing object when only specific properties require modification.

For example, the script below compares deleting and redrawing [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) to using box.set*() functions. On the first bar, it declares the redrawnBoxes and updatedBoxes [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) and executes a [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) to push 25 [box](https://www.tradingview.com/pine-script-reference/v6/#type_box) elements into them.
