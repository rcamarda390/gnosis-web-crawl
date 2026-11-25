---
title: "Functions: How can I calculate an average only when a certain condition is true?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Functions: How can I calculate an average only when a certain condition is true?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-functions-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-functions-6.md
---

# Functions

> Source: https://www.tradingview.com/pine-script-docs/faq/functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Functions: How can I calculate an average only when a certain condition is true?.

## How can I calculate an average only when a certain condition is true?

The usual methods of calculating averages, which were discussed in the [calculating averages section](by-subject/pine-script-docs/general/pine-script-docs-faq-functions.md) above, apply across all data points in a range. To calculate averages of only those values that occur under specific conditions, calculate conditional averages using custom functions.

The example script below imports a [library](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) called [ConditionalAverages](https://www.tradingview.com/script/9l0ZpuQU-ConditionalAverages/) and uses two of its functions:
- The avgWhen() function calculates the average volume of session opening bars across the entire dataset.
- The avgWhenLast() function averages the opening volumes for the last five session opening bars.

The condition for these conditional averages is session opening bars, which we determine using the [session.isfirstbar_regular](https://www.tradingview.com/pine-script-reference/v6/#var_session.isfirstbar_regular) variable.

```
//@version=6
indicator("Average session opening volume")

import PineCoders/ConditionalAverages/2 as PCca

// Color aqua for the session's opening bar, otherwise distinct colors for up/down volume columns.
color volumeColor = switch
    session.isfirstbar_regular => color.aqua
    close > open               => color.new(#D1D4DC, 65)
    =>                            color.new(#787B86, 65)

// Plot the volume columns.
plot(volume, "volume", volumeColor, 4, plot.style_histogram)
// Average volume over *all* session opening bars in the dataset.
plot(PCca.avgWhen(source = volume, condition = session.isfirstbar_regular), "avg. When", #FF00FF)
// Average volume over the last five opening bars.
plot(PCca.avgWhenLast(source = volume, condition = session.isfirstbar_regular, count = 5), "avgWhenInLast()", #00FF00)
```

## How can I calculate an average only when a certain condition is true? (cont. 1)

TipSome built-in functions, such as [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.sma) ignore the bars with [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values in their calculations. Therefore, it is possible to perform some condition-based calculations using these functions. For example, the call ta.sma(session.isfirstbar_regular ? volume : na, 5) returns the same result as the PCca.avgWhenLast() call in the example above, because its calculation includes only the [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) values from the latest five bars where the value of [session.isfirstbar_regular](https://www.tradingview.com/pine-script-reference/v6/#var_session.isfirstbar_regular) is true.

## How can I generate a random number?

Use the [math.random()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.random) function to generate pseudorandom numbers. This example script creates a circle plot with random RGB color values and a random y value between 0 and 1:

```
//@version=6
indicator("Random demo", overlay = false)

// Generate a pseudorandom price value (the default range is 0 to 1).
float y = math.random()
// Generate a color with red, green, and blue values as separate pseudorandom values between 0 and 255.
color plotColor = color.rgb(math.random(0, 255), math.random(0, 255), math.random(0, 255))
plot(series = y, title = "Random number", color = plotColor, linewidth = 2, style = plot.style_circles)
```

## How can I evaluate a filter I am planning to use?

To evaluate a filter, insert your filter code into the [Filter Information Box - PineCoders FAQ](https://www.tradingview.com/script/oTEP9DJF-Filter-Information-Box-PineCoders-FAQ/) script. This script conducts an impulse response analysis and shows the filter’s characteristics in a label on the chart.

For further details and a guide on integrating your filter into the code, refer to the publication’s description.
