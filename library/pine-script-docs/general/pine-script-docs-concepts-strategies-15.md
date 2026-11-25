---
title: "Strategies: Stop and stop-limit orders (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Stop and stop-limit orders (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-16.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Stop and stop-limit orders (cont. 2).

## Stop and stop-limit orders (cont. 2)

Below, we modified the previous script to simulate and visualize a stop-limit order. This script version includes the bar’s [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) as the limit price in the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command. It also creates additional drawings to show where the strategy activates the subsequent limit order and to visualize the limit price.

In example chart below, notice how the market price reaches the limit level on the next bar after the script creates the stop-limit order, but the strategy does not enter a position because the limit order is not yet active. After the market price reaches the stop level, the strategy places the subsequent limit order, and then the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) fills that order after the market price reverses to the limit level:

## Stop and stop-limit orders (cont. 3)

```
//@version=6
strategy("Stop-Limit order demo", overlay = true)

//@function Draws a line and a label with specified text at a given price level.
debugLabel(price, txt, lblColor, lineWidth = 1) =>
    label.new(
         bar_index, high, text = txt, color = lblColor, textcolor = color.white,
         style = label.style_label_lower_right, size = size.large
     )
    line.new(bar_index, close, bar_index, price, style = line.style_dotted, color = lblColor, width = lineWidth)
    line.new(
         bar_index, price, bar_index + 1, price, color = lblColor, extend = extend.right,
         style = line.style_dashed, width = lineWidth
     )

// Declare persistent variables to store the stop and limit prices.
var float stopPrice  = na
var float limitPrice = na

// Place a long stop-limit order and draw a label and lines 100 bars before the last bar.
if last_bar_index - bar_index == 100
    stopPrice  := close + syminfo.mintick * 800
    limitPrice := low
    debugLabel(limitPrice, "", color.gray)
    debugLabel(stopPrice, "Long Stop-Limit order created", color.teal)
    strategy.entry("Long", strategy.long, stop = stopPrice, limit = limitPrice)

// Draw another line and label when the strategy activates the limit order.
if high >= stopPrice
    debugLabel(limitPrice, "Limit order activated", color.green, 2)
    stopPrice := na
```

## Order placement and cancellation

The strategy.* namespace features the following five functions that simulate the placement of orders, known as order placement commands: [strategy.entry()](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), [strategy.order()](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), [strategy.exit()](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), [strategy.close()](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), and [strategy.close_all()](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md).

Additionally, the namespace includes the following two functions that cancel pending orders, known as order cancellation commands: [strategy.cancel()](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) and [strategy.cancel_all()](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md).

The sections below explain these commands, their unique characteristics, and how to use them.
