---
title: "Strategies: ​strategy.cancel()​ and ​strategy.cancel_all()​ (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​strategy.cancel()​ and ​strategy.cancel_all()​ (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-33.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-35.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​strategy.cancel()​ and ​strategy.cancel_all()​ (cont. 1).

## ​strategy.cancel()​ and ​strategy.cancel_all()​ (cont. 1)

The following strategy places a “buy” [limit order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) 500 ticks below the closing price 100 bars before the last chart bar with [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry), and it cancels the order on the next bar with [strategy.cancel()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.cancel). The script highlights the chart’s background to signify when it places and cancels the “buy” order, and it draws a horizontal [line](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) at the order’s price. As shown below, our example chart shows no entry marker when the market price crosses the horizontal line, because the strategy already cancels the order (when the chart’s background is orange) before the price reaches that level:

```
//@version=6
strategy("Cancel demo", "test", overlay = true)

//@variable Draws a horizontal line at the `limit` price of the "buy" order.
var line limitLine = na

//@variable Is `color.green` when the strategy places the "buy" order, `color.orange` when it cancels the order.
color bgColor = na

if last_bar_index - bar_index == 100
    float limitPrice = close - syminfo.mintick * 500
    strategy.entry("buy", strategy.long, limit = limitPrice)
    limitLine := line.new(bar_index, limitPrice, bar_index + 1, limitPrice, extend = extend.right)
    bgColor := color.new(color.green, 50)

if last_bar_index - bar_index == 99
    strategy.cancel("buy")
    bgColor := color.new(color.orange, 50)

bgcolor(bgColor)
```

The [strategy.cancel()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.cancel) command cancels all unfilled orders that have the specified entry ID. It does nothing if the specified id represents the ID of an order that does not exist. If the strategy has more than one unfilled order with the same entry ID, the command cancels all of them at once.

## ​strategy.cancel()​ and ​strategy.cancel_all()​ (cont. 2)

Below, we modified the previous script to place a “buy” limit order on three consecutive bars, starting 100 bars before the last chart bar. After placing all three orders, the strategy cancels them using a single [strategy.cancel()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.cancel) call with “buy” as the id argument, resulting in no new trades when the market price reaches any of the order prices indicated by the horizontal lines:

```
//@version=6
strategy("Multiple cancel demo", "test", overlay = true, pyramiding = 3)

//@variable Draws a horizontal line at the `limit` price of the "buy" order.
var line limitLine = na

//@variable Is `color.green` when the strategy places the "buy" order, `color.orange` when it cancels the order.
color bgColor = na

if last_bar_index - bar_index <= 100 and last_bar_index - bar_index >= 98
    float limitPrice = close - syminfo.mintick * 500
    strategy.entry("buy", strategy.long, limit = limitPrice)
    limitLine := line.new(bar_index, limitPrice, bar_index + 1, limitPrice, extend = extend.right)
    bgColor := color.new(color.green, 50)

if last_bar_index - bar_index == 97
    strategy.cancel("buy")
    bgColor := color.new(color.orange, 50)

bgcolor(bgColor)
```

Note that:
- We included pyramiding = 3 in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement, allowing three successive entries from [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) calls per position. The script would also achieve the same result without this setting if it called the [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) command instead, because a strategy’s [pyramiding](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) setting does not affect orders from that command.
