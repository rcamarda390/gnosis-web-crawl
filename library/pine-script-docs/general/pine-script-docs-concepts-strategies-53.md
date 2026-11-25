---
title: "Strategies: ​process_orders_on_close​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​process_orders_on_close​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-52.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-54.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​process_orders_on_close​ (cont. 2).

## ​process_orders_on_close​ (cont. 2)

If we add process_orders_on_close = true to the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement, broker emulator fills each market order on the same closing tick where the script creates it by default. After applying this change to the script above, the trade markers on the chart now align with the displayed background colors, indicating that each order fills immediately rather than at the next bar’s opening tick:

```
//@version=6
strategy("No delay for orders on close demo", overlay = true, process_orders_on_close = true)

//@variable A translucent blue or red on each bar where a `strategy.entry()` call executes.
color entryColor = na

if bar_index % 10 == 0
    // Place a long entry order and assign a blue color to `entryColor` if a short position or no position is open.
    if strategy.position_size <= 0
        strategy.entry("Buy", strategy.long)
        entryColor := color.new(color.blue, 80)
    // Otherwise, place a short entry order and assign a red color to `entryColor`.
    else
        strategy.entry("Sell", strategy.short)
        entryColor := color.new(color.red, 80)

// Highlight the chart's background to indicate when the entry orders occur.
bgcolor(entryColor, title = "Entry order highlight")
```

TipThe [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) and [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close_all) commands feature an immediately parameter, which enables programmers to remove the delay for closing market orders without affecting the behavior of other order placement commands. If the value is true, the broker emulator fills the resulting market order on the same tick where the strategy calls the command. If false (the default), the behavior of the order depends on the strategy’s “Order execution delay” setting.

## Simulating trading costs

Strategy performance reports are more relevant and meaningful when they include potential real-world trading costs. Without modeling the potential costs associated with their trades, traders may overestimate a strategy’s historical profitability, potentially leading to suboptimal decisions in live trading. Pine Script strategies include inputs and parameters for simulating trading costs in performance results.

## Commission

Commission is the fee that a broker/exchange charges when executing orders. The commission can be a flat fee per order, a fee per contract/share/lot/unit, or a percentage of the total transaction value. Programmers can specify the default commission settings for their strategies by including [commission_type and commission_value](https://www.tradingview.com/pine-script-docs/declaration-statements/#commission_type-and-commission_value) arguments in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement. If not specified, the strategy applies no commission to filled orders. Users can override the specified defaults by adjusting the “Commision” inputs in the strategy’s “Settings/Properties” tab.

The following script is a simple strategy that enters a long position using 2% of its available equity when the current [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value is the highest value over a user-specified length, and closes the trade when the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value is the lowest across that same number of bars. Because the declaration statement does not specify any commission_* arguments, the strategy simulates transactions without any commission by default:
