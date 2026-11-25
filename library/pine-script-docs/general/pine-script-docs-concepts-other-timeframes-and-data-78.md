---
title: "Other timeframes and data: Requesting footprints on other datasets (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Requesting footprints on other datasets (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-77.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-79.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Requesting footprints on other datasets (cont. 6).

## Requesting footprints on other datasets (cont. 6)

The above script raises an error because its outputs (in this case, its [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md)) depend on both the pocMA and requestedMA variables, and the values of those variables depend on two separate footprint requests – one for the script’s main dataset and the other for the dataset retrieved by the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call. Both of these requests count toward the total number of [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) calls, even though one of those calls is not defined explicitly in the code.

A simple way to resolve this error is to remove one of the script’s two [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) calls. As explained in the [Compiled tokens](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) section of the [Limitations](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) page, the Pine Script compiler automatically discards code that a script’s outputs do not depend on, including request.*() calls. Therefore, if we remove the plot of the pocMA series, for example, the [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) call defined explicitly in the global scope does not execute. Instead, only the [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) call copied into the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call’s context executes, because that is the only one that the script’s outputs now require:

## Requesting footprints on other datasets (cont. 7)

```
//@version=6
indicator("Removed footprint request demo")

//@variable The size of each footprint row, expressed in ticks.
int ticksInput = input.int(100, "Ticks per row", 1)

//#region
// Although this code is still defined in the global scope, it does *not* execute in this scope, because the script's
// outputs no longer depend on the data assigned to the `fp`, `poc`, or `pocMA` variables now that we removed the
// `plot(pocMA)` call.

footprint  fp    = request.footprint(ticksInput)
volume_row poc   = na(fp) ? na : fp.poc()
float      pocMA = ta.sma(na(poc) ? na : math.avg(poc.up_price(), poc.down_price()), 5)
//#endregion

// This request still copies all code in the region above to calculate a POC average on the "1D" timeframe.
// The compiler does not discard this request, including the `request.footprint()` call that executes in its context,
// because the script still uses the `requestedMA` variable in its outputs.
float requestedMA = request.security(syminfo.tickerid, "1D", pocMA)

// If we plot only the `requestedMA` series, and *not* the `pocMA` series, the "Too many `request.footprint()` calls"
// error no longer occurs, because the script no longer requires two separate footprint requests to determine its outputs.
// The only footprint request that it requires now is the one copied into the `request.security()` call's context.
plot(requestedMA, "Daily POC MA", color.purple, 3)
```

## Requesting footprints on other datasets (cont. 8)

Note that:
- Although the pocMA variable declaration and its dependencies no longer execute directly, the [Pine Profiler](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) displays performance details next to that code in the Pine Editor. Those details represent the performance of the copied calculations that execute within the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call’s context in this case, as the profiler cannot display that information elsewhere. See the [When requesting other contexts](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) section of the [Profiling and optimization](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) page to learn more about this behavior.
