---
title: "Strategies: Market orders"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Market orders."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-13.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Market orders.

## Market orders

A market order is the simplest type of order. A market order is an instruction to buy or sell an instrument as soon as possible, irrespective of the price. Therefore, the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) always executes it on the next available tick. Most [order placement commands](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) generate market orders by default, but also include parameters for creating other types of orders.

The example script below alternates between placing long and short market orders in cycles of a specified length. When the [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) value is divisible by twice the input length, the script generates a long market order. If the [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) value is divisible by the input length but not by twice the length, the script places a short market order instead. The script also draws [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) to indicate bars on which it creates the orders:

## Market orders (cont. 1)

```
//@version=6
strategy("Market order demo", overlay = true)

//@variable The number of bars between long and short entries.
int lengthInput = input.int(10, "Cycle length", 1)

//@function Displays a specified string in a label at the current bar's high.
debugLabel(string txt, color lblColor) => label.new(
     bar_index, high, text = txt, color = lblColor, textcolor = color.white,
     style = label.style_label_lower_right, size = size.large
 )

//@variable Is `true` every `2 * lengthInput` bars, and `false` otherwise.
bool longCondition = bar_index % (2 * lengthInput) == 0
//@variable Is `true` every `lengthInput` bars, and `false` otherwise.
bool shortCondition = bar_index % lengthInput == 0

// Generate a long market order with a green label when the long condition occurs.
if longCondition
    debugLabel("Long market order created", color.green)
    strategy.entry("My Long Entry Id", strategy.long)
// Otherwise, generate a short market order with a red label when the short condition occurs.
else if shortCondition
    debugLabel("Short market order created", color.red)
    strategy.entry("My Short Entry Id", strategy.short)
```

Note that:
- This script uses the default [calculation behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md): it executes once on each bar’s closing tick. Therefore, as indicated by the labels and trade markers, the broker emulator fills each new order at the open of the following bar.
- The [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command can automatically reverse an open position in the opposite direction. See the [Reversing positions](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section below for more information.
