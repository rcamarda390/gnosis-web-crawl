---
title: "Strategies: Position sizing (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Position sizing (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-35.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-37.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Position sizing (cont. 1).

## Position sizing (cont. 1)

```
//@version=6
strategy(
    "Orders with specified quantities demo", overlay = true,
    default_qty_type = strategy.cash, default_qty_value = 5000
)

int   length      = input.int(20, "Length", 1)
float longAmount  = input.float(4.0, "Long Amount", 0.0)
float shortAmount = input.float(2.0, "Short Amount", 0.0)

float highest = ta.highest(length)
float lowest  = ta.lowest(length)

switch
    low == lowest   => strategy.entry("Buy", strategy.long, longAmount)
    high == highest => strategy.entry("Sell", strategy.short, shortAmount)
```

Notice that although we’ve included default_qty_type and default_qty_value arguments in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement, the strategy does not use this default setting to size its orders. Instead, the specified qty value in the entry commands takes precedence. To use the strategy’s default order size, we must remove the qty arguments from the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) calls or set their values to [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).

Below, we edited the previous script by including [ternary](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) expressions for the qty arguments in both [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) calls. These expressions replace input values of 0 with [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). Now, if the specified longAmount or shortAmount value is 0, the corresponding entry orders use the strategy’s default order size instead, as we see below:

## Position sizing (cont. 2)

```
//@version=6
strategy(
    "Orders using default quantities demo", overlay = true,
    default_qty_type = strategy.cash, default_qty_value = 5000
)

int   length      = input.int(20, "Length", 1)
float longAmount  = input.float(0.0, "Long Amount", 0.0)
float shortAmount = input.float(0.0, "Short Amount", 0.0)

float highest = ta.highest(length)
float lowest  = ta.lowest(length)

switch
    low == lowest   => strategy.entry("Buy", strategy.long, longAmount == 0.0 ? na : longAmount)
    high == highest => strategy.entry("Sell", strategy.short, shortAmount == 0.0 ? na : shortAmount)
```
