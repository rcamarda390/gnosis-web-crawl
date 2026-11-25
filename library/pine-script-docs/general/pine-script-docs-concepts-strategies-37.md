---
title: "Strategies: Closing a market position"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Closing a market position."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-36.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-38.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Closing a market position.

## Closing a market position

By default, strategies close a market position using the First In, First Out (FIFO) method. If a strategy uses this behavior, any exit order closes or reduces the position starting with the first open trade, even if the exit command specifies the entry ID of a different open trade. To override this default behavior, include close_entries_rule = "ANY" in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement.

The following example script places “Buy1” and “Buy2” entry orders sequentially, starting 100 bars before the latest chart bar. When the position size is 0, it calls the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command to place the “Buy1” order for five units. After the strategy’s position size matches the size of that order, the second [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) call places the “Buy2” order for ten units. The strategy then creates “bracket” exit orders [for both entries](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) using a single [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call without a from_entry argument. For visual reference, the script also plots the [strategy.position_size](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.position_size) value in a separate pane:

```
//@version=6
strategy("Exit demo", pyramiding = 2)

float positionSize = strategy.position_size

if positionSize == 0 and last_bar_index - bar_index <= 100
    strategy.entry("Buy1", strategy.long, 5)
else if positionSize == 5
    strategy.entry("Buy2", strategy.long, 10)
else if positionSize == 15
    strategy.exit("bracket", loss = 10, profit = 10)

plot(positionSize, "Position size", color.lime, 4, plot.style_histogram)
```

## Closing a market position (cont. 1)

Note that:
- We included pyramiding = 2 in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement, allowing two successive entries from [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) calls per position.

Each time the market price triggers an exit order, the above script exits from the open position, starting with the oldest open trade. This FIFO behavior applies even if we explicitly specify an exit from “Buy2” before “Buy1” in the code.

The script version below calls the [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) command with “Buy2” as the id argument, and it includes “Buy1” as the from_entry argument in the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call. The [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) from the [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) call executes on the next available tick. Therefore, the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) fills it before the [take-profit](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) and [stop-loss](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) orders from the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call:

```
//@version=6
strategy("Exit demo", pyramiding = 2)

float positionSize = strategy.position_size

if positionSize == 0 and last_bar_index - bar_index <= 100
    strategy.entry("Buy1", strategy.long, 5)
else if positionSize == 5
    strategy.entry("Buy2", strategy.long, 10)
else if positionSize == 15
    strategy.close("Buy2")
    strategy.exit("bracket", "Buy1", loss = 10, profit = 10)

plot(positionSize, "Position size", color.lime, 4, plot.style_histogram)
```
