---
title: "Strategies: ​strategy.close()​ and ​strategy.close_all()​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​strategy.close()​ and ​strategy.close_all()​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-32.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-34.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​strategy.close()​ and ​strategy.close_all()​ (cont. 2).

## ​strategy.close()​ and ​strategy.close_all()​ (cont. 2)

Note that:
- We included pyramiding = 3 in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement, allowing the script to generate up to three entries per position using [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) calls.

The [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close_all) command generates a [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) to close any open position. Unlike [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close), this command does not link to any specific entry ID. Using the [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close_all) command is helpful when a strategy must exit as soon as possible from a position consisting of multiple open trades with different entry IDs.

The script below places “A”, “B”, and “C” entry orders sequentially based on the number of open trades as tracked by the [strategy.opentrades](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.opentrades) variable. Then, it calls the [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close_all) command to create a single order that closes the entire position on the following bar:

```
//@version=6
strategy("Close multiple ID demo", "test", overlay = true, pyramiding = 3)

switch strategy.opentrades
    0 => strategy.entry("A", strategy.long)
    1 => strategy.entry("B", strategy.long)
    2 => strategy.entry("C", strategy.long)
    3 => strategy.close_all()
```

## ​strategy.cancel()​ and ​strategy.cancel_all()​

The [strategy.cancel()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.cancel) and [strategy.cancel_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.cancel_all) commands allow strategies to cancel unfilled orders before the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) processes them. These order cancellation commands are most helpful when working with price-based orders, including all orders from [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) calls and the orders from [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) or [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) calls that include limit or stop arguments.

The [strategy.cancel()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.cancel) command has a required id parameter, which specifies the ID of the entry or exit orders to cancel. The [strategy.cancel_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.cancel_all) command does not have such a parameter because it cancels all unfilled orders, regardless of ID.

The following strategy calls the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command to place a “buy” [limit order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) 500 ticks below the closing price while executing on the bar that is 100 bars before the latest bar. Then, on the next bar, it calls the [strategy.cancel()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.cancel) command to cancel the order before the broker emulator executes it.
