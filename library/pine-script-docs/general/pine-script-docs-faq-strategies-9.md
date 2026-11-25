---
title: "Strategies: How can I execute a trade partway through a bar?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: How can I execute a trade partway through a bar?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-10.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: How can I execute a trade partway through a bar?.

## How can I execute a trade partway through a bar?

On [historical bars](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md), Pine scripts can access only a single set of [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) (OHLC) data per bar. Consequently, strategies are calculated once, at the close of each bar. This limitation means it’s not possible to evaluate logical conditions that occur mid-bar, such as a price cross, on historical data.

#### Using ​calc_on_every_tick​

Strategies running on [realtime bars](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) can simulate orders partway through a bar by enabling the [calc_on_every_tick](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) parameter. This setting allows the strategy to process each tick (incoming price update) and execute trades on the tick after a logical condition occurs.

NoticeIn contrast to realtime bars, historical bars do not contain data for each incoming tick. Those bars contain only confirmed price data. Consequently, a strategy that enables calculation on every tick might [repaint](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md) on elapsed realtime bars after reloading, because those bars become historical and no longer contain data for each tick before their close. Therefore, we recommend setting calc_on_every_tick to false while backtesting.

#### Using predefined prices

## How can I execute a trade partway through a bar? (cont. 1)

Stop or limit orders at predefined prices can execute orders partway through a bar, even when the strategy does not enable the calc_on_every_tick parameter. This method is effective on both realtime and historical data. Even though orders are processed on the close of historical bars, the broker emulator simulates an order fill at the predefined price level, if the broker determines that price has hit that level during the bar. For information about the assumptions that the broker emulator makes about price movements, see the [Broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section of the User Manual.

The following example script uses stop and limit orders to exit a trade partway through a bar. The script calls the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) function with the stop and limit parameters, determining the specific price levels at which the trade will exit.

```
//@version=6
strategy("Predefined price exit demo", overlay = true)

int exitPercentInput = input.int(1, "Exit %", minval = 1, maxval = 99)
float exitPercent = exitPercentInput / 100

//@variable Is `true` on every 100th bar.
bool buyCondition = bar_index % 100 == 0

var float stopLoss   = na
var float takeProfit = na

// Place orders when `buyCondition` is true and we are not in a position.
if buyCondition and strategy.position_size == 0.0
    stopLoss   := close * (1 - exitPercent)
    takeProfit := close * (1 + exitPercent)
    strategy.entry("buy", strategy.long)
    strategy.exit("exit", "buy", stop = stopLoss, limit = takeProfit)

// Set `stopLoss` and `takeProfit` to `na` when price touches either, i.e., when the strategy simulates an exit.
if low <= stopLoss or high >= takeProfit
    stopLoss   := na
    takeProfit := na

plot(stopLoss,   "SL", color.red,   style = plot.style_linebr)
plot(takeProfit, "TP", color.green, style = plot.style_linebr)
```
