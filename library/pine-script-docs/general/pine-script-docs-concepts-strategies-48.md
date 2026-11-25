---
title: "Strategies: ​calc_on_order_fills​ (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​calc_on_order_fills​ (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-47.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-49.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​calc_on_order_fills​ (cont. 3).

## ​calc_on_order_fills​ (cont. 3)

It’s crucial to note that enabling some strategies to execute after order fills can cause [lookahead bias](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) on historical bars. As a strategy executes across a dataset’s history while using this setting, [built-in variables](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) that store price and volume data for the current bar – including [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), and [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) – consistently hold the bar’s final values. Consequently, if the strategy uses these built-ins to control order logic on the ticks within a historical bar, it may produce misleading backtest results, as the logic relies on data that would not be available in live trading until the market reaches the bar’s closing tick. Furthermore, the strategy’s apparent future awareness on historical bars is impossible to reproduce on realtime bars. The bottom of the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) typically displays a warning banner when the “On order fill” execution setting is active to inform users about this behavior.

## ​calc_on_order_fills​ (cont. 4)

The following example demonstrates a simple strategy that produces lookahead bias when using the “On order fill” execution setting. The script calls the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command to place a long market order, then calls the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) command to place a take-profit order at the current bar’s [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) value. By default, the script places the entry order at the current bar’s closing tick, and the broker emulator fills that order at the open of the following bar. The order fill on that bar triggers an additional execution, causing the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call to set the exit level to that bar’s high price. As shown below, on most historical bars where the script enters a new long trade, it then exits the trade at the bar’s exact high. This behavior is misleading, because knowing the exact high of a bar on the opening tick – let alone numerous consecutive times – is impossible to achieve in real-world trading:

## ​calc_on_order_fills​ (cont. 5)

```
//@version=6
strategy(
    "Lookahead bias in orders demo", calc_on_order_fills = true,
    default_qty_type = strategy.percent_of_equity, default_qty_value = 2
)

//@variable A persistent variable that updates to hold the current bar's opening time.
//          The script uses this variable to limit the executions of the order placement
/           commands.
varip int openTime = 0

//@variable Holds a string to append to each order's ID to indicate the trade number.
string num = str.tostring(strategy.closedtrades)

if openTime != time
    strategy.entry("Buy" + num, strategy.long)

    // Create a take-profit order to exit the open trade at the current `high` value.
    // When an entry order fills on a historical bar's opening tick, the call below
    // typically places the take-profit order at that bar's **final** high price.
    // This behavior is extremely **misleading**, and not reproducible on realtime bars,
    // because it is impossible to know the final high of a bar before the bar closes.
    strategy.exit("Exit" + num, limit = high)

openTime := time
```
