---
title: "Strategies: How do I filter trades by a date or time range? (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: How do I filter trades by a date or time range? (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-7.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: How do I filter trades by a date or time range? (cont. 2).

## How do I filter trades by a date or time range? (cont. 2)

Note that:
- We use the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) function to calculate whether bars are outside the user-defined session times. For additional details on integrating session data in Pine Script, refer to the [Sessions](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) section in the User Manual.
- We set the confirm argument to true for the inputs that define the time range. When the script is first added to the chart, it prompts the user to confirm the values by clicking on the chart.
- We use a constant string TZ in our script to represent the time zone (set to "GMT+0" by default). Adjust this string to the local time zone or the exchange’s time zone. We use a constant rather than an input so that we can include the time zone in input titles.

## Why are my orders executed on the bar following my triggers?

Each historical bar in a chart is composed of a single set of [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) (OHLC) data. Pine scripts execute on this data once per historical bar, at the close of the bar.

So that results are consistent between historical and realtime bars, strategies also execute at the close of realtime bars. The next possible moment for an order to be filled is the beginning of the next bar.

Users can [alter a strategy’s calculation behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) by configuring strategies to process orders at the close of the signal bar instead, by selecting the “Fill orders/On bar close” setting in the “Settings/Properties” tab. Programmers can do the same by setting the [process_orders_on_close](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) parameter to true in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement:

```
//@version=6
strategy("My Strategy", process_orders_on_close = true, ...)
```

## Why are my orders executed on the bar following my triggers? (cont. 1)

An alternative method is to specify the immediately parameter as true in a [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) or [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close_all) function call. This setting causes the broker emulator to close a position on the same tick that the strategy creates the close order – meaning, when bar closes instead of the beginning of the next one. The [process_orders_on_close](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) parameter affects all closing orders in the strategy, whereas the immediately parameter affects only the close order in which it is used.

However, processing orders on close might not give accurate results. For instance, if an alert occurs at the close of the session’s last bar, the actual order can be executed only on the next trading day, since the bar is already closed. In contrast, the emulator would simulate the order being filled at the previous day’s close. This discrepancy can lead to repainting, where the behavior of the strategy’s simulation on historical bars differs from that seen in live trading.
