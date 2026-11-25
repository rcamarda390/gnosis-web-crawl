---
title: "Techniques: How can I count touches of a specific level? (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/techniques
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Techniques: How can I count touches of a specific level? (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-13.md
---

# Techniques

> Source: https://www.tradingview.com/pine-script-docs/faq/techniques · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Techniques: How can I count touches of a specific level? (cont. 1).

## How can I count touches of a specific level? (cont. 1)

```
//@version=6
indicator("Median Touches", "", overlay = false)

int medianLengthInput  = input.int(100, "Median calculation: Number of previous closes")
int touchesLengthInput = input.int(50,  "Number of previous bars to check for price touches")
float median = ta.percentile_nearest_rank(close, medianLengthInput, 50)
// Don"t count neutral touches when price doesn't move.
bool barUp = close > open
bool barDn = close < open
// Bar touches median.
bool medianTouch    = high    > median and low  < median
bool gapOverMedian  = high[1] < median and low  > median
bool gapUnderMedian = low[1]  > median and high < median
// Record touches.
int medianTouchUp = medianTouch and barUp or gapOverMedian  ? 1 : 0
int medianTouchDn = medianTouch and barDn or gapUnderMedian ? 1 : 0
// Count touches over the last n bars.
float touchesUp = math.sum(medianTouchUp, touchesLengthInput)
float touchesDn = math.sum(medianTouchDn, touchesLengthInput)
// —————————— Plots
// Markers
plotchar(medianTouchUp, "medianTouchUp", "▲", location.belowbar, color.lime, force_overlay = true)
plotchar(medianTouchDn, "medianTouchDn", "▼", location.abovebar, color.red, force_overlay = true)
// Median
plot(median, "Median", color.orange, force_overlay = true)
// Base areas.
plot( touchesUp, "Touches Up", color.green,  style = plot.style_columns)
plot(-touchesDn, "Touches Dn", color.maroon, style = plot.style_columns)
// Exceeding area.
float minTouches     = math.min(touchesUp, touchesDn)
bool  minTouchesIsUp = touchesUp < touchesDn
basePlus  = plot(minTouches, "Base Plus", display = display.none)
hiPlus    = plot(not minTouchesIsUp ? touchesUp : na, "High Plus", display = display.none)
baseMinus = plot(-minTouches, "Base Plus", display = display.none)
loMinus   = plot(minTouchesIsUp ? -touchesDn : na, "Low Minus", display = display.none)
fill(basePlus,  hiPlus,  color.lime)
fill(baseMinus, loMinus, color.red)
```

## How can I know if something is happening for the first time since the beginning of the day?

One way is to use the [ta.barssince()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.barssince) function to check if the number of bars since the last occurrence of a condition, plus one, is greater than the number of bars since the beginning of the new day.

Another method is to use a persistent state to decide whether an event can happen. When the timeframe changes to a new day, the state is reset to allow the event. If the condition occurs while the state allows it, an event triggers. When the event triggers, the state is set so so as not to allow the event.

The following example script shows both methods.

```
//@version=6
indicator("First time today example", "", true)

bool isUpCandle = close > open

// ————— Method 1.
int barsSincePreviousUpCandle = ta.barssince(isUpCandle[1])
int barsSinceStartOfDay = ta.barssince(timeframe.change("1D")) - 1
bool previousUpCandleWasNotToday = barsSincePreviousUpCandle > barsSinceStartOfDay
bool isFirstToday1 = isUpCandle and previousUpCandleWasNotToday
plotchar(isFirstToday1, "isFirstToday1", "•", location.top, color = color.silver, size = size.normal)

plot(barsSinceStartOfDay, "barsSinceStartOfDay", display=display.data_window)

// ————— Method 2.
var bool hadUpCandleToday = false  // This is a persistent state.
bool     isFirstToday2    = false  // This is a one-off event.
if timeframe.change("1D")  // When the day begins..
    hadUpCandleToday := false  // we have not yet had an up candle today, so reset the state.
if isUpCandle and not hadUpCandleToday  // If this is the first up candle today..
    hadUpCandleToday := true  // set the persistent state
    isFirstToday2    := true  // and update the event.
plotchar(isFirstToday2, "isFirstToday2", "•", location.top, color = color.yellow, size = size.small)
```
