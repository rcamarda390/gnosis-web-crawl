---
title: "Strategies: Why is my strategy repainting? (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Why is my strategy repainting? (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-30.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-32.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Why is my strategy repainting? (cont. 1).

## Why is my strategy repainting? (cont. 1)

- Since strategies and their alerts execute at the close of a historical bar, the next possible moment for an entry order to be filled is the beginning of the next bar. However, the [process_orders_on_close](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) setting causes the strategy to use the close price of the bar where the condition is met for its order prices instead. See the FAQ entry [Why are my orders executed on the bar following my triggers?](by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md) for more information.

To avoid repainting, set the [calc_on_every_tick](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), [calc_on_order_fills](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), and [process_orders_on_close](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) parameters to false in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement.

Additionally, using unfixed data from a higher timeframe can cause repainting. If the data from the higher timeframe changes during the higher timeframe bar, this can change the script’s oputput for historical bars. Ensure that strategies use only fixed values from a higher timeframe, as described in the [Avoiding repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page.

Although these are the most common causes of repainting in strategies, they are not the only causes. For additional information, refer to the [Repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md) page in the User Manual.

## How do I turn off alerts for stop loss and take profit orders?

In automated trading strategies, it is common practice to set stop-loss and take-profit orders at the same time as an entry order, using the alert from the entry order as a trigger. In this case, sending alerts for the stop-loss and take-profit order fills can be unnecessary or even problematic. To disable alerts for a specific order placement command, set the disable_alert parameter to true. The broker emulator still simulates the fills for these orders, but sends no alerts for them.

Here is an example of an order fill command with this parameter set:

```
strategy.exit("Exit", stop = stopLevel, limit = limitLevel, disable_alert = true)
```

[

Previous

#### Programming](/pine-script-docs/faq/programming)[

Next

#### Strings and formatting](/pine-script-docs/faq/strings-and-formatting)
