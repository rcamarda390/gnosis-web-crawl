---
title: "Declaration statements: ​calc_on_every_tick​, ​calc_on_order_fills​, ​calc_on_every_history_tick​, and ​process_orders_o"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​calc_on_every_tick​, ​calc_on_order_fills​, ​calc_on_every_history_tick​, and ​process_orders_o."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-19.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​calc_on_every_tick​, ​calc_on_order_fills​, ​calc_on_every_history_tick​, and ​process_orders_o.

## ​calc_on_every_tick​, ​calc_on_order_fills​, ​calc_on_every_history_tick​, and ​process_orders_on_close​ (cont. 4)

```
//@version=6
strategy("`process_orders_on_close` demo", overlay = true, process_orders_on_close = false)

// Calculate fast and slow moving averages.
float fastMA = ta.ema(close, 13)
float slowMA = ta.ema(close, 26)

// Set long and short order conditions based on crosses of the moving averages.
//@variable Is `true` if `fastMA` crosses above `slowMA`.
bool longCondition = ta.crossover(fastMA, slowMA)
//@variable Is `true` if `fastMA` crosses under `slowMA`.
bool shortCondition = ta.crossunder(fastMA, slowMA)
if longCondition
    strategy.entry("buy", strategy.long)
if shortCondition
    strategy.entry("sell", strategy.short)

// Plot the moving averages, and highlight the bars where order conditions occur.
plot(fastMA, "Fast MA", color.blue,   linewidth = 2)
plot(slowMA, "Slow MA", color.orange, linewidth = 2)
// Highlights background blue if long entry condition occurs, or orange if short entry condition occurs.
bgcolor(longCondition ? color.new(color.blue, 85) : shortCondition ? color.new(color.orange, 80) : na)
```

If we include process_orders_on_close = true in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement, the broker emulator is no longer limited to filling our strategy’s orders on the next available tick by default. Instead, it fills the orders immediately on each bar’s close:

## ​calc_on_every_tick​, ​calc_on_order_fills​, ​calc_on_every_history_tick​, and ​process_orders_on_close​ (cont. 5)

```
//@version=6
strategy("`process_orders_on_close` demo", overlay = true, process_orders_on_close = true)

// Calculate fast and slow moving averages.
float fastMA = ta.ema(close, 13)
float slowMA = ta.ema(close, 26)

// Set long and short order conditions based on crosses of the moving averages.
//@variable Is `true` if `fastMA` crosses above `slowMA`.
bool longCondition = ta.crossover(fastMA, slowMA)
//@variable Is `true` if `fastMA` crosses under `slowMA`.
bool shortCondition = ta.crossunder(fastMA, slowMA)
if longCondition
    strategy.entry("buy", strategy.long)
if shortCondition
    strategy.entry("sell", strategy.short)

// Plot the moving averages, and highlight the bars where order conditions occur.
plot(fastMA, "Fast MA", color.blue,   linewidth = 2)
plot(slowMA, "Slow MA", color.orange, linewidth = 2)
// Highlights background blue if long entry condition occurs, or orange if short entry condition occurs.
bgcolor(longCondition ? color.new(color.blue, 85) : shortCondition ? color.new(color.orange, 80) : na)
```

NoticeForcing orders to fill on a bar’s close can be helpful in some scenarios, such as when backtesting manual strategies where traders enter or exit positions immediately before the market closes. However, it’s crucial to understand that it can also cause misleading results in some cases, because creating and filling orders on the same tick is not typically possible in real-world trading.

See the [Altering calculation behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section of the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page to learn more about the calc_on_every_tick, calc_on_order_fills, calc_on_every_history_tick, and process_orders_on_close parameters. For detailed information about how scripts execute on historical and realtime bars, and how these parameters affect executions, refer to the [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) page.
