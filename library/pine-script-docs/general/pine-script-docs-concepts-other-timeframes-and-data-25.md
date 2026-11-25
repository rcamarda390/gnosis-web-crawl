---
title: "Other timeframes and data: Requestable data (cont. 12)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Requestable data (cont. 12)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-24.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-26.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Requestable data (cont. 12).

## Requestable data (cont. 12)

```
//@version=6
indicator("Requesting user-defined functions demo", "Weighted Bollinger Bands", true)

//@variable The timeframe of the request.
string timeframe = input.timeframe("480", "Timeframe")

//@function     Calculates Bollinger Bands with a custom weighted basis.
//@param source The series of values to process.
//@param length The number of bars in the calculation.
//@param mult   The standard deviation multiplier.
//@param weight The series of weights corresponding to each `source` value.
//@returns      A tuple containing the basis, upper band, and lower band respectively.
weightedBB(float source, int length, float mult = 2.0, float weight = 1.0) =>
    //@variable The basis of the bands.
    float ma = math.sum(source * weight, length) / math.sum(weight, length)
    //@variable The standard deviation from the `ma`.
    float dev = 0.0
    // Loop to accumulate squared error.
    for i = 0 to length - 1
        difference = source[i] - ma
        dev += difference * difference
    // Divide `dev` by the `length`, take the square root, and multiply by the `mult`.
    dev := math.sqrt(dev / length) * mult
    // Return the bands.
    [ma, ma + dev, ma - dev]

// Request weighted bands calculated on the chart symbol's prices over 20 bars from the
// last confirmed bar on the `timeframe`.
[basis, highBand, lowBand] = request.security(
     syminfo.tickerid, timeframe, weightedBB(close[1], 20, 2.0, (high - low)[1]), lookahead = barmerge.lookahead_on
 )

// Plot the values.
basisPlot = plot(basis, "Basis", color.orange, 2)
upperPlot = plot(highBand, "Upper", color.teal, 2)
lowerPlot = plot(lowBand, "Lower", color.maroon, 2)
fill(upperPlot, lowerPlot, color.new(color.gray, 90), "Background")
```

## Requestable data (cont. 13)

Note that:
- We offset the source and weight arguments in the weightedBB() call used as the expression in [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) and used [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.lookahead_on) to ensure the requested results reflect the last confirmed values from the timeframe on realtime bars. See [this section](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) to learn more.

#### Chart points

[Chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) are objects that represent coordinates on the chart. [Lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), [polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), and [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) use these objects to set their display locations.

The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function can use the ID of a [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) instance in its expression argument, allowing scripts to retrieve chart coordinates from other contexts.

## Requestable data (cont. 14)

The example below requests a tuple of historical [chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) from a higher timeframe and uses them to draw [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) on the chart. The script declares the topLeft and bottomRight variables that reference [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) IDs from the last confirmed bar. It then uses [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to request a [tuple](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) containing the IDs of [chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) representing the topLeft and bottomRight from a higherTimeframe.

When a new bar starts on the higherTimeframe, the script draws a new box using the time and price coordinates from the requestedTopLeft and requestedBottomRight chart points:
