---
title: "Strategies: ​strategy.oca.cancel​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​strategy.oca.cancel​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-38.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-40.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​strategy.oca.cancel​.

## ​strategy.oca.cancel​

If an order placement command uses [strategy.oca.cancel](https://www.tradingview.com/pine-script-reference/v6/#const_strategy.oca.cancel) as its oca_type argument, the strategy completely cancels the resulting order if another order from the same OCA group executes first.

To understand how this OCA type impacts a strategy’s orders, consider the following script, which places orders when the ma1 value crosses the ma2 value. If the [strategy.position_size](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.position_size) value is 0 when the cross occurs, the strategy places two [stop orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) using [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) calls. The first is a long order at the bar’s high, and the second is a short order at the bar’s low. If the strategy already has an open position during the cross, it calls the [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close_all) command to close the position with a [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md):

```
//@version=6
strategy("OCA Cancel Demo", overlay=true)

float ma1 = ta.sma(close, 5)
float ma2 = ta.sma(close, 9)

if ta.cross(ma1, ma2)
    if strategy.position_size == 0
        strategy.order("Long",  strategy.long, stop = high)
        strategy.order("Short", strategy.short, stop = low)
    else
        strategy.close_all()

plot(ma1, "Fast MA", color.aqua)
plot(ma2, "Slow MA", color.orange)
```

## ​strategy.oca.cancel​ (cont. 1)

Depending on the price action, the strategy might fill both stop orders before creating the closing market order. In that case, the strategy exits the position without executing the [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close_all) call because both orders have the same size. We see this behavior in the chart below, where the strategy alternated between filling the “Long” and “Short” orders a few times without executing an order from the [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close_all) command:

To eliminate cases in which the strategy fills the “Long” and “Short” orders before evaluating the [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close_all) call, we can instruct it to cancel one of the orders after the broker emulator fills the other. Below, we included “Entry” as the oca_name argument and [strategy.oca.cancel](https://www.tradingview.com/pine-script-reference/v6/#const_strategy.oca.cancel) as the oca_type argument in both [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) calls. Now, after the either the “Long” or “Short” order fills, the strategy cancels the other order and waits for the market order from the [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close_all) command to close the position:

```
//@version=6
strategy("OCA Cancel Demo", overlay=true)

float ma1 = ta.sma(close, 5)
float ma2 = ta.sma(close, 9)

if ta.cross(ma1, ma2)
    if strategy.position_size == 0
        strategy.order("Long",  strategy.long, stop = high, oca_name = "Entry", oca_type = strategy.oca.cancel)
        strategy.order("Short", strategy.short, stop = low, oca_name = "Entry", oca_type = strategy.oca.cancel)
    else
        strategy.close_all()

plot(ma1, "Fast MA", color.aqua)
plot(ma2, "Slow MA", color.orange)
```
