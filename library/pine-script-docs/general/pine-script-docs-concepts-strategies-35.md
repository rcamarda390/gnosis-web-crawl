---
title: "Strategies: ​strategy.cancel()​ and ​strategy.cancel_all()​ (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​strategy.cancel()​ and ​strategy.cancel_all()​ (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-34.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-36.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​strategy.cancel()​ and ​strategy.cancel_all()​ (cont. 3).

## ​strategy.cancel()​ and ​strategy.cancel_all()​ (cont. 3)

The [strategy.cancel()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.cancel) and [strategy.cancel_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.cancel_all) commands can cancel orders of any type, including [market orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). However, it is important to note that either command can cancel a market order only if its call occurs on the same script execution as the order placement command. The cancellation command has no effect if the call happens after that point, because the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) always fills market orders by the next available tick.

The example below places a “buy” market order with a [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) call 100 bars before the latest bar. Then, it attempts to cancel that order with a [strategy.cancel_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.cancel_all) call on the next bar. The cancellation command does not affect the “buy” order in this case. The broker emulator fills the market order on the next bar’s opening tick, before the script executes the [strategy.cancel_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.cancel_all) call:

```
//@version=6
strategy("Cancel market demo", overlay = true)

//@variable Is `color.green` when the strategy places the "buy" order, `color.orange` when it tries to cancel the order.
color bgColor = na

if last_bar_index - bar_index == 100
    strategy.entry("buy", strategy.long)
    bgColor := color.new(color.green, 50)

if last_bar_index - bar_index == 99
    strategy.cancel_all()
    bgColor := color.new(color.orange, 50)

bgcolor(bgColor)
```

## Position sizing

Pine Script strategies feature two ways to control the sizes of the orders that open and modify positions:
- Set a default fixed quantity type and value for the orders. Programmers can specify defaults for these properties by including [default_qty_type and default_qty_value](by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md) arguments in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement. Script users can adjust these defaults via the “Default order size” inputs in the “Settings/Properties” tab.
- Include a non-na qty argument in the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) or [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) call. If a call to either of these commands specifies a non-na qty value, that call ignores the strategy’s default quantity type and value and places an order for qty contracts/shares/lots/units instead.

The following example uses [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) calls with different qty arguments for long and short trades. When the current bar’s [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) equals the lowest value, the script places a “Buy” order to enter a long position of longAmount units. Otherwise, when the [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) equals the highest value, it places a “Sell” order to enter a short position of shortAmount units:
