---
title: "pine-script-docs errors--CE10117: Changing code identifiers (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10117
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10117: Changing code identifiers (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-5.md
---

# pine-script-docs errors--CE10117

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10117 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10117: Changing code identifiers (cont. 1).

## Changing code identifiers (cont. 1)

```
//@version=6
indicator("Changing code identifiers demo")

calculateExponentialMovingAverage(float sourceSeries, int lengthFactor) =>
    float smoothingFactor = 2.0 / (lengthFactor + 1.0)
    float exponentialMovingAverage = na
    exponentialMovingAverage := (
        nz(exponentialMovingAverage[1], sourceSeries) * (1 - smoothingFactor) + sourceSeries * smoothingFactor
    )

float fastExponentialMovingAverage = calculateExponentialMovingAverage(sourceSeries = close, lengthFactor = 12)
float slowExponentialMovingAverage = calculateExponentialMovingAverage(sourceSeries = close, lengthFactor = 26)

float movingAverageConvergenceDivergence = fastExponentialMovingAverage - slowExponentialMovingAverage
float signalMovingAverage = calculateExponentialMovingAverage(movingAverageConvergenceDivergence, lengthFactor = 9)
float histogramLineValue = movingAverageConvergenceDivergence - signalMovingAverage

plot(series = movingAverageConvergenceDivergence, title = "MACD", color = color.blue)
plot(series = signalMovingAverage, title = "Signal", color = color.orange)
plot(
    series = histogramLineValue, title = "Histogram",
    color = histogramLineValue > 0 ? color.green : color.red, style = plot.style_columns
)
```

The script version below reduces the verbosity of all the script’s identifiers and changes the function calls to use positional arguments instead of named arguments. Although the code is now visibly more compact, it still translates to the same IL form as the previous version:

```
//@version=6
indicator("Changing code identifiers demo")

ema(src, len) =>
    sf = 2.0 / (len + 1.0)
    float ma = na
    ma := nz(ma[1], src) * (1 - sf) + src * sf

maFast = ema(src = close, len = 12)
maSlow = ema(src = close, len = 26)

macd = maFast - maSlow
sig = ema(macd, len = 9)
hist = macd - sig

plot(macd, "MACD", color.blue)
plot(sig, "Signal", color.orange)
plot(hist, "Histogram", hist > 0 ? color.green : color.red, style = plot.style_columns)
```

## Changing code identifiers (cont. 2)

Note that:
- We also removed [type keywords](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) from most of the variable and parameter declarations. If a declaration does not include a type keyword, the compiler automatically infers the appropriate type based on how the script uses the variable or parameter. Therefore, omitting type keywords typically does not affect the size of the IL translation.

NoteUnlike most user-defined identifiers, the names of [enum](by-subject/pine-script-docs/general/pine-script-docs-language-enums.md) members can impact the size of a compiled script. If an enum member does not have an assigned title, the member’s title is the “const string” representation of its name, and that value is embedded directly into the script’s IL form if the script uses it. See the [Shortening or removing constant strings](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md) section for more information.
