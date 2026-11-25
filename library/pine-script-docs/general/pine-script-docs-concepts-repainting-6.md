---
title: "Repainting: Repainting ​request.security()​ calls (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/repainting
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Repainting: Repainting ​request.security()​ calls (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting-7.md
---

# Repainting

> Source: https://www.tradingview.com/pine-script-docs/concepts/repainting · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Repainting: Repainting ​request.security()​ calls (cont. 2).

## Repainting ​request.security()​ calls (cont. 2)

```
//@version=6
indicator("Repainting vs non-repainting `request.security()` demo", overlay = true)

//@variable The timeframe to request data from.
string higherTimeframe = input.timeframe("30", "Timeframe")

if timeframe.in_seconds() > timeframe.in_seconds(higherTimeframe)
    runtime.error("The 'Timeframe' input is smaller than the chart's timeframe. Choose a higher timeframe.")

//@variable The current `close` requested from the `higherTimeframe`. Fluctuates without confirmation on realtime bars.
float repaintingClose = request.security(syminfo.tickerid, higherTimeframe, close)
//@variable The last confirmed `close` requested from the `higherTimeframe`.
// Behaves the same on historical and realtime bars.
float nonRepaintingClose = request.security(
     syminfo.tickerid, higherTimeframe, close[1], lookahead = barmerge.lookahead_on
 )

// Plot the values.
plot(repaintingClose, "Repainting close", color.new(color.purple, 50), 8)
plot(nonRepaintingClose, "Non-repainting close", color.teal, 3)
// Plot a shape when a new `higherTimeframe` starts.
plotshape(timeframe.change(higherTimeframe), "Timeframe change marker", shape.square, location.top, size = size.small)
// Color the background on realtime bars.
bgcolor(barstate.isrealtime ? color.new(color.orange, 60) : na, title = "Realtime bar highlight")
```

Note that:
- The script uses the [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) function to mark the chart when a new bar starts on the specified higher timeframe.
- This script calls [runtime.error()](https://www.tradingview.com/pine-script-reference/v6/#fun_runtime.error) to raise a custom runtime error if the higherTimeframe value represents a timeframe that is lower than the chart’s timeframe.
- On historical bars, the repaintingClose series has a new value at the end of each timeframe, and the nonRepaintingClose has a new value at the start of each timeframe.

## Repainting ​request.security()​ calls (cont. 3)

For the sake of easy reusability, below is a simple a noRepaintSecurity() function that one can apply in their scripts to request non-repainting higher-timeframe values:

```
//@function Requests non-repainting `expression` values from the context of the `symbol` and `timeframe`.
noRepaintSecurity(symbol, timeframe, expression) =>
    request.security(symbol, timeframe, expression[1], lookahead = barmerge.lookahead_on)
```

Note that:
- The [1] offset to the series and the use of lookahead = barmerge.lookahead_on are interdependent. Neither can be removed without compromising the integrity of the function.
- Unlike a plain [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call, a call to this wrapper function cannot use a tuple as the expression argument. For multi-element requests, programmers can pass the ID of an [object](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) of a [user-defined type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) whose fields contain the desired elements.
