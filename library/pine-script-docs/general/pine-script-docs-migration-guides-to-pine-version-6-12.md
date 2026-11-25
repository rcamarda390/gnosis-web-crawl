---
title: "To Pine Script® version 6: ​strategy.exit()​ evaluates parameter pairs"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: ​strategy.exit()​ evaluates parameter pairs."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-13.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: ​strategy.exit()​ evaluates parameter pairs.

## ​strategy.exit()​ evaluates parameter pairs

The [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) function has three sets of relative and absolute parameters that define price levels for exit order calculations. The relative parameters profit, loss, and trail_points specify the [take-profit](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) and [stop-loss](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) levels and [trailing stop](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) activation level as tick distances from the entry price. In contrast, the absolute parameters limit, stop, and trail_price specify the exit and trail activation prices directly.

In Pine v5, a [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call containing arguments for both the relative and absolute parameters that define a price level for the same exit order always prioritizes the absolute parameter and ignores the relative one. For instance, a call that includes a limit and profit argument consistently places take-profit orders at the limit value. It never places an exit order using the profit distance.

In Pine v6, if a [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call contains arguments for related absolute and relative parameters, it evaluates both specified levels and uses the one that the market price is expected to trigger first.

## ​strategy.exit()​ evaluates parameter pairs (cont. 1)

The example below demonstrates how the behavior of this command differs for v5 and v6 scripts. This v5 script creates a long [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) and an exit order [bracket](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) on each 28th bar. The [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call contains arguments for the relative parameters that determine take-profit and stop-loss levels (profit and loss), and it includes arguments for the absolute parameters (limit and stop). The profit and loss arguments are both 0, which would result in consistent exits at the entry price if the command used them. However, the command never uses these values to determine the exit order levels because the limit and stop parameters always take precedence when they have specified values:

```
//@version=5
strategy("`strategy.exit()` with parameter pairs demo", overlay = true, margin_long = 100, margin_short = 100)

//@variable The 14-bar Average True Range.
float atr = ta.atr(14)

if bar_index % 28 == 0
    strategy.entry("Buy", strategy.long)
    strategy.exit("Exit", "Buy", profit = 0, limit = close + 2.0 * atr, loss = 0, stop = close - 2.0 * atr)
```

If we convert the script to Pine v6, its behavior changes. Instead of prioritizing the absolute limit and stop parameters exclusively, the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) command always prioritizes the price levels that will trigger exits first. In this example, the market price reaches the limit or stop value after the profit and loss distance of 0 ticks. Consequently, the command ignores the limit and stop values and places its exit orders at the entry price, which causes the strategy to exit each trade immediately after opening it:

## ​strategy.exit()​ evaluates parameter pairs (cont. 2)

```
//@version=6
strategy("`strategy.exit()` with parameter pairs demo", overlay = true, margin_long = 100, margin_short = 100)

//@variable The 14-bar Average True Range.
float atr = ta.atr(14)

if bar_index % 28 == 0
    strategy.entry("Buy", strategy.long)
    strategy.exit("Exit", "Buy", profit = 0, limit = close + 2.0 * atr, loss = 0, stop = close - 2.0 * atr)
```

## History-referencing operator

Pine v6 contains several changes to referencing the history of values.
