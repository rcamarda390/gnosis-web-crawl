---
title: "Other timeframes and data: Avoiding repainting (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Avoiding repainting (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-41.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-43.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Avoiding repainting (cont. 4).

## Avoiding repainting (cont. 4)

```
//@version=6
indicator("Avoiding LTF repainting demo", overlay = true)

//@variable The lower timeframe of the requested data.
string lowerTimeframe = input.timeframe("1", "Timeframe")

//@variable The first intrabar `close` requested from the `lowerTimeframe` on each bar.
//          Only works as intended on historical bars.
float requestedClose = request.security(syminfo.tickerid, lowerTimeframe, close, lookahead = barmerge.lookahead_on)

// Plot the `requestedClose`.
plot(requestedClose, "First intrabar close", linewidth = 3)
// Highlight the background on realtime bars.
bgcolor(barstate.isrealtime ? color.new(color.orange, 60) : na, title = "Realtime bar Highlight")
```

One can mitigate this behavior and track the values from the first intrabar, or any available intrabar in the chart bar, by using [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) since it maintains an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) of intrabar values ordered by the times they come in. Here, we call [array.first()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.first) on a requested [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) of intrabar data to retrieve the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) price from the first available intrabar in each chart bar:

## Avoiding repainting (cont. 5)

```
//@version=6
indicator("Avoiding LTF repainting demo", overlay = true)

//@variable The lower timeframe of the requested data.
string lowerTimeframe = input.timeframe("1", "Timeframe")

//@variable An array of intrabar `close` values requested from the `lowerTimeframe` on each bar.
array<float> requestedCloses = request.security_lower_tf(syminfo.tickerid, lowerTimeframe, close)

//@variable The first intrabar `close` on each bar with available data.
float firstClose = requestedCloses.size() > 0 ? requestedCloses.first() : na

// Plot the `firstClose`.
plot(firstClose, "First intrabar close", linewidth = 3)
// Highlight the background on realtime bars.
bgcolor(barstate.isrealtime ? color.new(color.orange, 60) : na, title = "Realtime bar Highlight")
```

Note that:
- While [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) is more optimized for handling historical and realtime intrabars, it’s still possible in some cases for minor repainting to occur due to data differences from the provider, as outlined above.
- This code may not show intrabar data on all available chart bars, depending on how many intrabars each chart bar contains, as request.*() functions can retrieve up to 200,000 intrabars from an LTF context. The maximum number of requestable intrabars depends on the user’s [plan](https://www.tradingview.com/pricing/). See [this](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) section of the [Limitations](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) page for more information.
