---
title: "Strategies: ​strategy.close()​ and ​strategy.close_all()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​strategy.close()​ and ​strategy.close_all()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-31.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-33.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​strategy.close()​ and ​strategy.close_all()​.

## ​strategy.close()​ and ​strategy.close_all()​

The [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) and [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close_all) commands generate orders to exit from an open position. Unlike [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit), which creates price-based exit orders (e.g., [stop-loss](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md)), these commands generate [market orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) that the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) fills on the next available tick, irrespective of the price.

The example script below demonstrates a simple strategy that enters and exits a position using only [market orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). The script executes a [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) call to place a “buy” market order once every 50 bars, then calls the [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) command to close any open “buy” trade 25 bars later:

```
//@version=6
strategy("Close demo", "test", overlay = true)

//@variable Is `true` on every 50th bar.
buyCond = bar_index % 50 == 0
//@variable Is `true` on every 25th bar except for those that are divisible by 50.
sellCond = bar_index % 25 == 0 and not buyCond

if buyCond
    strategy.entry("buy", strategy.long)
if sellCond
    strategy.close("buy")

bgcolor(buyCond  ? color.new(color.blue, 90) : na)
bgcolor(sellCond ? color.new(color.red, 90) : na)
```

## ​strategy.close()​ and ​strategy.close_all()​ (cont. 1)

Notice that the [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) call in this script uses “buy” as its required id argument. Unlike [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit), this command’s id parameter specifies the entry ID of an open trade. It does not represent the ID of the resulting exit order. If a market position consists of multiple open trades with the same entry ID, a single [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) call with that ID as its id argument generates a single [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) to close all of those trades in one transaction.

The following script creates a “buy” order using a [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) call once every 25 bars, and it calls the [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) command with "buy" as its id argument to close all open trades with that entry ID once every 100 bars. The market order from the [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) call closes the entire position in this case because every open trade in the position has the same “buy” entry ID:

```
//@version=6
strategy("Multiple close demo", "test", overlay = true, pyramiding = 3)

//@variable Is `true` on every 100th bar.
sellCond = bar_index % 100 == 0
//@variable Is `true` on every 25th bar except for those that are divisible by 100.
buyCond = bar_index % 25 == 0 and not sellCond

if buyCond
    strategy.entry("buy", strategy.long)
if sellCond
    strategy.close("buy")

bgcolor(buyCond  ? color.new(color.blue, 90) : na)
bgcolor(sellCond ? color.new(color.red, 90) : na)
```
