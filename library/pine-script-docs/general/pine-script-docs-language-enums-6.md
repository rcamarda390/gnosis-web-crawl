---
title: "Enums: Collecting enum members (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/enums
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Enums: Collecting enum members (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-enums.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-enums-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-enums-7.md
---

# Enums

> Source: https://www.tradingview.com/pine-script-docs/language/enums · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Enums: Collecting enum members (cont. 2).

## Collecting enum members (cont. 2)

```
//@version=6
indicator("Collecting enum members demo", overlay = true)

//@enum An enumeration of named signal states.
enum Signal
    strongBuy  = "Strong buy"
    buy        = "Buy"
    neutral    = "Neutral"
    sell       = "Sell"
    strongSell = "Strong sell"

//@variable The number of bars in the signal calculation.
int lengthInput = input.int(50, "Length", 2)

//@variable A map of `Signal.*` keys and "int" values counting the number of bars with each signal state.
//          Allowed keys: `Signal.strongBuy`, `Signal.buy`, `Signal.neutral`, `Signal.sell`, `Signal.strongSell`, `na`.
var map<Signal, float> signalCounters = map.new<Signal, float>()

//@variable A single-cell table displaying the key-value pairs of the `signalCounters` map.
var table infoTable = table.new(position.top_right, 1, 1, chart.fg_color)

if barstate.isfirst
    // Put `Signal.*`-"int" pairs into the `signalCounters` map to establish insertion order.
    signalCounters.put(Signal.strongBuy, 0)
    signalCounters.put(Signal.buy, 0)
    signalCounters.put(Signal.neutral, 0)
    signalCounters.put(Signal.sell, 0)
    signalCounters.put(Signal.strongSell, 0)
    // Initialize the `infoTable` cell.
    infoTable.cell(0, 0, text_color = chart.bg_color, text_halign = text.align_left, text_size = size.large)

// Calculate the EMA and Percent rank of `source` data over `length` bars.
float ema  = ta.ema(close, lengthInput)
float rank = ta.percentrank(close, lengthInput)

//@variable A `Signal` member representing the current signal state based on `ema` and `rank` values.
Signal signalState = switch
    close > ema => rank > 70 ? Signal.strongBuy  : rank > 50 ? Signal.buy  : Signal.neutral
    close < ema => rank < 30 ? Signal.strongSell : rank < 50 ? Signal.sell : Signal.neutral
    => Signal.neutral

// Add 1 to the value in the `signalCounters` map associated with the `signalState` key.
signalCounters.put(signalState, signalCounters.get(signalState) + 1)

// Update the `infoTable` cell's text using the keys and values from the `signalCounters` map on the last bar.
if barstate.islast
    string tableText = ""
    for [state, count] in signalCounters
        tableText += str.tostring(state) + ": " + str.tostring(count) + "\n"
    infoTable.cell_set_text(0, 0, str.trim(tableText))
```

## Collecting enum members (cont. 3)

Note that:
- The signalCounters map can contain up to six key-value pairs, as the Signal enum has five predefined values, plus a possible value of [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), and [maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) cannot contain repetitive keys.
- The script declares the signalCounters variable using the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword, signifying that the assigned [map](https://www.tradingview.com/pine-script-reference/v6/#type_map) instance persists across executions.
- On the first chart bar, the script uses five [map.put()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.put) calls to establish the insertion order of keys in the signalCounters map. See [this section](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) of the [Maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) page for more information.
- To minimize resource usage, the script declares the infoTable variable and initializes the referenced table’s cell only on the first bar, and then updates the cell’s text on the latest bar. See the [Reducing drawing updates](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) section of the [Profiling and optimization](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) page to learn more.
