---
title: "Visuals: Using lines (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/visuals
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Visuals: Using lines (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-4.md
---

# Visuals

> Source: https://www.tradingview.com/pine-script-docs/faq/visuals · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Visuals: Using lines (cont. 1).

## Using lines (cont. 1)

```
//@version=6
indicator("Diagonal lines", overlay = true, max_lines_count = 500)

int lookbackInput = input.int(defval=10, title="Lookback Bars", minval=1)

enum PivotState  // Stores the state of the pivot detection.
    none        // Start from zero.
    hadPivot    // Have we found a pivot?
    hadCounter  // Have we had a down candle for a high or a up candle for a low?

var PivotState highState = PivotState.none, var PivotState lowState = PivotState.none  // Create state objects.

updatePivotState(PivotState state, bool foundPivot, bool counterCandle, bool newExtreme, bool isConfirmedPivot) =>
    if newExtreme  // Start again if we make a new high/low.
        PivotState.none
    else
        switch state  // Progress the state when we get the right events.
            PivotState.none       => foundPivot ?       PivotState.hadPivot : state
            PivotState.hadPivot   => counterCandle ?    PivotState.hadCounter : state
            PivotState.hadCounter => isConfirmedPivot ? PivotState.none : state
            => state  // Default: persist.

// Calculate the events.
float highestHigh = ta.highest(high, lookbackInput)
float lowestLow   = ta.lowest( low,  lookbackInput)
bool  foundHigh   = high[1] == highestHigh[1] and high < highestHigh[1]
bool  foundLow    = low[1]  == lowestLow[1] and low > lowestLow[1]
bool  newHigh     = high >= highestHigh
bool  newLow      = low  <= lowestLow

// Update the state.
bool isConfirmedHigh = highState == PivotState.hadCounter and close > open
bool isConfirmedLow  = lowState  == PivotState.hadCounter and close < open
highState := updatePivotState(highState, foundHigh, close < open, newHigh, isConfirmedHigh)
lowState  := updatePivotState(lowState, foundLow, close > open, newLow, isConfirmedLow)

// Store the price and bar index of the pivots.
var float pivotHighPrice = na,    var float pivotLowPrice = na
var int   pivotHighBarIndex = na, var int   pivotLowBarIndex = na
if foundHigh
    pivotHighPrice := high[1]
    pivotHighBarIndex := bar_index[1]
if foundLow
    pivotLowPrice := low[1]
    pivotLowBarIndex := bar_index[1]

// Store the current and previous high and low points.
var chart.point prevHighPivot = na, var chart.point highPivot = na
var chart.point prevLowPivot  = na, var chart.point lowPivot = na
var line        pivotHighLine = na, var line        pivotLowLine = na

// Draw the lines
drawPivotLine(chart.point prevPivot, line prevLine, int barIndex, float price) =>
    if not na(prevPivot)
        line.set_color(prevLine, price < prevPivot.price ? color.red : color.green)
        newLine = line.new(x1=prevPivot.index, y1=prevPivot.price, x2=barIndex, y2=price, color=color.white, width=2)
        newLine

if isConfirmedHigh
    prevHighPivot := highPivot  // Shift current to previous
    highPivot := chart.point.from_index(pivotHighBarIndex, pivotHighPrice)
    pivotHighLine := drawPivotLine(prevHighPivot, pivotHighLine, pivotHighBarIndex, pivotHighPrice)

if isConfirmedLow
    prevLowPivot := lowPivot  // Shift current to previous
    lowPivot := chart.point.from_index(pivotLowBarIndex, pivotLowPrice)
    pivotLowLine := drawPivotLine(prevLowPivot, pivotLowLine, pivotLowBarIndex, pivotLowPrice)
```
