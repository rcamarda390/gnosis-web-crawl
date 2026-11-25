---
title: "Profiling and optimization: Interpreting profiled results (cont. 14)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Interpreting profiled results (cont. 14)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-11.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Interpreting profiled results (cont. 14).

## Interpreting profiled results (cont. 14)

```
//@version=6
indicator("User-defined functions with `request.*()` calls demo", overlay = true)

int multInput = input.int(10, "Length multiplier", 1)

string tickerID = ticker.heikinashi(syminfo.tickerid)

getCompositeAvg(string symbol, int lengthMult) =>
    request.security(
         symbol, timeframe.period, math.avg(
             ta.wma(close, lengthMult), ta.wma(close, 2 * lengthMult), ta.wma(close, 3 * lengthMult),
             ta.wma(close, 4 * lengthMult), ta.wma(close, 5 * lengthMult), ta.wma(close, 6 * lengthMult),
             ta.wma(close, 7 * lengthMult), ta.wma(close, 8 * lengthMult), ta.wma(close, 9 * lengthMult),
             ta.wma(close, 10 * lengthMult)
         )
     )

plot(getCompositeAvg(tickerID, multInput), "Composite average", linewidth = 3)
```

After profiling the script, users might be surprised to see that the runtime results shown inside the function's body heavily exceed the results shown for the single getCompositeAvg() call:

The results appear this way since the translated script includes internal modifications that moved the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call and its expression outside the function's scope, and the Profiler has no way to represent the results from those calculations other than displaying them next to the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) line in this scenario. The code below roughly illustrates how the translated script looks:

## Interpreting profiled results (cont. 15)

```
//@version=6
indicator("User-defined functions with `request.*()` calls demo", overlay = true)

int multInput = input.int(10, "Length multiplier")

string tickerID = ticker.heikinashi(syminfo.tickerid)

secExpr(int lengthMult)=>
    math.avg(
         ta.wma(close, lengthMult), ta.wma(close, 2 * lengthMult), ta.wma(close, 3 * lengthMult),
         ta.wma(close, 4 * lengthMult), ta.wma(close, 5 * lengthMult), ta.wma(close, 6 * lengthMult),
         ta.wma(close, 7 * lengthMult), ta.wma(close, 8 * lengthMult), ta.wma(close, 9 * lengthMult),
         ta.wma(close, 10 * lengthMult)
     )

float sec = request.security(tickerID, timeframe.period, secExpr(multInput))

getCompositeAvg(float s) =>
    s

plot(getCompositeAvg(sec), "Composite average", linewidth = 3)
```

Note that:
- The secExpr() code represents the separate function used by [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to calculate the required expression in the requested context.
- The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call takes place in the outer scope, outside the getCompositeAvg() function.
- The translation substantially reduced the local code of getCompositeAvg(). It now solely returns a value passed into it, as all the function's required calculations take place outside its scope. Due to this reduction, the function call's performance results will not reflect any of the time spent on the data request's required calculations.

#### Insignificant, unused, and redundant code
