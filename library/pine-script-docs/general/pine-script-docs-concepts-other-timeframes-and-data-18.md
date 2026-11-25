---
title: "Other timeframes and data: Timeframes (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Timeframes (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-19.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Timeframes (cont. 3).

## Timeframes (cont. 3)

The intrabar that the function returns data from on each historical chart bar depends on the lookahead value in the function call. When using [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.lookahead_on), it will return the first available intrabar from the chart period. When using [barmerge.lookahead_off](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.lookahead_off), it will return the last intrabar from the chart period. On realtime bars, it returns the last available value of the expression from the timeframe, regardless of the lookahead value, as the realtime intrabar information retrieved by the function is not yet sorted.

This script retrieves [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) data from the valid timeframe closest to a fourth of the size of the chart timeframe. It makes two calls to [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) with different lookahead values. The first call uses [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.lookahead_on) to access the first intrabar value in each chart bar. The second uses the default lookahead value ([barmerge.lookahead_off](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.lookahead_off)), which requests the last intrabar value assigned to each chart bar. The script [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) the outputs of both calls on the chart to compare the difference:

## Timeframes (cont. 4)

```
//@version=6
indicator("Lower timeframe security demo", overlay = true)

//@variable The valid timeframe closest to 1/4 the size of the chart timeframe.
string lowerTimeframe = timeframe.from_seconds(int(timeframe.in_seconds() / 4))

//@variable The `close` value on the `lowerTimeframe`. Represents the first intrabar value on each chart bar.
float firstLTFClose = request.security(syminfo.tickerid, lowerTimeframe, close, lookahead = barmerge.lookahead_on)
//@variable The `close` value on the `lowerTimeframe`. Represents the last intrabar value on each chart bar.
float lastLTFClose = request.security(syminfo.tickerid, lowerTimeframe, close)

// Plot the values.
plot(firstLTFClose, "First intrabar close", color.teal, 3)
plot(lastLTFClose, "Last intrabar close", color.purple, 3)
// Highlight the background on realtime bars.
bgcolor(barstate.isrealtime ? color.new(color.orange, 70) : na, title = "Realtime background highlight")
```

## Timeframes (cont. 5)

Note that:
- The script determines the value of the lowerTimeframe by calculating the number of seconds in the chart timeframe with [timeframe.in_seconds()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.in_seconds), then dividing by four and converting the result to a [valid timeframe string](by-subject/pine-script-docs/general/pine-script-docs-concepts-timeframes.md) via [timeframe.from_seconds()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.from_seconds).
- The plot of the series without lookahead ([purple](https://www.tradingview.com/pine-script-reference/v6/#var_color.purple)) aligns with the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value on the chart timeframe, as this is the last intrabar value in the chart bar.
- Both [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) calls return the same value (the current [close](https://www.tradingview.com/pine-script-reference/v6/#var_close)) on each realtime bar, as shown on the bars with the [orange](https://www.tradingview.com/pine-script-reference/v6/#var_color.orange) background.
- Scripts can retrieve up to 200,000 intrabars from a lower-timeframe context. The number of chart bars with available intrabar data varies with the requested lower timeframe, the calc_bars_count value, and the user’s plan. For more information, see [this](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) section of the [Limitations](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) page.
