---
title: "Strategies: How can I exit a trade in the same bar as it opens?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: How can I exit a trade in the same bar as it opens?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-11.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: How can I exit a trade in the same bar as it opens?.

## How can I exit a trade in the same bar as it opens?

Sometimes, traders want to enter and exit trades on the same bar. By default, if an exit condition occurs during the same bar that a trade is opened, the broker emulator closes the trade at the open of the next bar. To learn why this happens, refer to [this FAQ entry](by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md).

To override this default behavior, either specify exit prices, or exit with a market order at the bar close.

#### Specifying exit prices

If the entry command also sets stop-loss or take-profit orders to trigger an exit when certain price levels are reached, then the trade can exit during the same bar that it opens.

In the following example script, the trade exits within the same bar if the price hits either of the defined profit or loss levels. Setting small profit and loss values increases the likelihood of triggering an exit within the entry bar, although the trade could hit those levels for the first time in a subsequent bar instead.

```
//@version=6
strategy("Exit on entry bar with specific price", overlay = true)

int exitTickSizeInput = input.int(10, "Exit if price moves this many ticks", minval = 1)

//@variable Is `true` on every 100th bar.
bool buyCondition = bar_index % 10 == 0

// Place orders when `buyCondition` is true and we are not in a position.
if buyCondition and strategy.position_size == 0.0
    strategy.entry("buy", strategy.long)
    strategy.exit("exit", "buy", profit = exitTickSizeInput, loss = exitTickSizeInput)
```

#### Using a market order at bar close

Another method to exit a trade in the same bar that it opens is to use a market order at the bar’s close, by setting the immediately argument to true in the [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) function.

## How can I exit a trade in the same bar as it opens? (cont. 1)

In the following example script, if the buy order is opened, the strategy closes the position at the end of the entry bar. Scripts can call the [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) function conditionally within a local block if necessary. For simplicity, in this example we apply the command to every entry.

```
//@version=6
strategy("Exit on entry bar with market order", overlay = true)

//@variable Is `true` on every 100th bar.
bool buyCondition = bar_index % 10 == 0

// Place orders when `buyCondition` is true and we are not in a position.
if buyCondition and strategy.position_size == 0.0
    strategy.entry("buy", strategy.long)

strategy.close("buy", immediately = true)
```

NoticeThe immediately parameter operates in a similar way to [process_orders_on_close](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), but it is specific to the [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) and [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close_all) functions. The emulator calculates the close order using bar closing prices, but the same prices might not always be attainable in realtime trading. Additionally, this behavior can cause [repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md).
