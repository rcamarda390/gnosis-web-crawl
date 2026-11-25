---
title: "Other timeframes and data: Requesting footprints on other datasets (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Requesting footprints on other datasets (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-76.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-78.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Requesting footprints on other datasets (cont. 3).

## Requesting footprints on other datasets (cont. 3)

Note that:
- The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call includes [barmerge.gaps_on](https://www.tradingview.com/pine-script-reference/v6/#const_barmerge.gaps_on) as the [gaps](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) argument to return a non-na [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) ID only on the first chart bar of each new HTF period, because the script does not require new footprint data on every bar.
- The script calls the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) and [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) functions to retrieve the expected opening and closing timestamps for the current HTF period. The box drawings use these timestamps as their left and right coordinates.

Any [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) or [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) call whose expression depends on [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) objects counts toward the total number of [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) calls, because such requests copy all code required to calculate the result on the retrieved dataset. A script raises a runtime error if its outputs depend on data from more than one unique [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) call, regardless of whether those requests execute on the script’s main dataset or on the datasets fetched by other request.*() calls.

## Requesting footprints on other datasets (cont. 4)

Consider the following script, which defines a calculation that requests volume footprint data for the current dataset, computes a moving average of the POC row’s median price, then declares a pocMA variable to store the average. The script uses the variable as the expression argument in a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call to calculate the average POC level on the “1D” timeframe, then assigns the result to the requestedMA variable. Lastly, the script attempts to plot both the pocMA and requestedMA series on the chart, but fails and raises a runtime error:

## Requesting footprints on other datasets (cont. 5)

```
//@version=6
indicator("Too many footprint requests demo")

//@variable The size of each footprint row, expressed in ticks.
int ticksInput = input.int(100, "Ticks per row", 1)

//#region
// The code in this region is copied into the `request.security()` call's context, because all of it affects
// the `pocMA` variable used as the call's `expression` argument.

// Request the ID of a `footprint` object.
footprint fp = request.footprint(ticksInput)
// Get the `volume_row` ID for the POC row if the requested `footprint` ID is not `na`.
volume_row poc = na(fp) ? na : fp.poc()
// Calculate a moving average of the POC row's midpoint.
float pocMA = ta.sma(na(poc) ? na : math.avg(poc.up_price(), poc.down_price()), 5)
//#endregion

// Retrieve the `pocMA` value calculated on the "1D" timeframe.
// This request copies all code in the region above and evaluates it on the requested dataset.
// Therefore, it executes its own separate version of the `request.footprint()` call.
float requestedMA = request.security(syminfo.tickerid, "1D", pocMA)

// Using *both* the `pocMA` and `requestedMA` variables in the script's outputs causes a *runtime error*,
// because the variables' values depend on *two* different footprint requests: one for the chart's timeframe,
// and the other for the requested timeframe.
plot(requestedMA, "Daily POC MA", color.purple, 3)
plot(pocMA,       "Chart POC MA", color.blue,   3)
```
