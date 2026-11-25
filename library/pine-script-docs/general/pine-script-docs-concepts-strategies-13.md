---
title: "Strategies: Limit orders"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Limit orders."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-14.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Limit orders.

## Limit orders

A limit order is an instruction to buy or sell an instrument at a specific price or better (lower than specified for long orders, and higher than specified for short orders), irrespective of the time. To simulate a limit order in a strategy script, pass a price value to the limit parameter of an applicable [order placement command](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md).

When the market price reaches a limit order’s value, or crosses it in the favorable direction, the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) fills the order at that value or a better price. When a strategy generates a limit order at a worse value than the current market price (higher for long orders and lower for short orders), the emulator fills the order on the next available tick rather than waiting for the market price to reach that value.

For example, when the following script executes on the bar that is 100 bars before the latest bar, it calls the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command with a limit argument to generate a long limit order 800 ticks above the bar’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value. The script also draws a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) on the bar where it creates the order, and it draws a horizontal [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) to visualize the order’s price:

## Limit orders (cont. 1)

```
//@version=6
strategy("Limit order demo", overlay = true)

//@function Draws a line and a label with specified text at a given price level.
debugLabel(float price, string txt) =>
    label.new(
         bar_index, price, text = txt, color = color.teal, textcolor = color.white,
         style = label.style_label_lower_right, size = size.large
     )
    line.new(
         bar_index, price, bar_index + 1, price, color = color.teal, extend = extend.right,
         style = line.style_dashed
     )

// Place a long limit order and draw a label and line 100 bars before the last bar.
if last_bar_index - bar_index == 100
    float limitPrice = close - syminfo.mintick * 800
    debugLabel(limitPrice, "Long Limit order created")
    strategy.entry("Long", strategy.long, limit = limitPrice)
```

Notice that the label and the start of the line in the chart above occur several bars before the “Long” entry marker. The [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) cannot fill the limit order while the market price remains above the limitPrice value, because that value is a worse price for the long trade. After the price subsequently drops and reaches the order’s price, the emulator fills the order mid-bar at that price.

If we change the previous example to place a long limit order above the bar’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value rather than below, the broker emulator fills the order on the next available tick – similar to a [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) – because the closing price is already a more favorable value for the long trade. In the script version below, we set the limit order’s price to 800 ticks above the bar’s close to demonstrate this effect:

## Limit orders (cont. 2)

```
//@version=6
strategy("Limit order demo", overlay = true)

//@function Draws a line and a label with specified text at a given price level.
debugLabel(float price, string txt) =>
    label.new(
         bar_index, price, text = txt, color = color.teal, textcolor = color.white,
         style = label.style_label_lower_right, size = size.large
     )
    line.new(
         bar_index, price, bar_index + 1, price, color = color.teal, extend = extend.right,
         style = line.style_dashed
     )

// Place a long limit order and draw a label and line 100 bars before the last bar.
if last_bar_index - bar_index == 100
    float limitPrice = close + syminfo.mintick * 800
    debugLabel(limitPrice, "Long Limit order created")
    strategy.entry("Long", strategy.long, limit = limitPrice)
```
