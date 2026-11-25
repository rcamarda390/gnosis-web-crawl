---
title: "Strategies: How do I set an advanced stop-loss order?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: How do I set an advanced stop-loss order?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-5.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: How do I set an advanced stop-loss order?.

## How do I set an advanced stop-loss order?

Scripts can use different types of exits that are more advanced than simply closing the position at a predetermined level.

Bracket orders

A bracket order is a pair of orders that close the position if price moves far enough in either direction. Scripts can combine a stop-loss and take-profit order within a single [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) function call. See the FAQ entry about [bracket orders](by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md) for more details.

Trailing stop losses

A trailing stop loss is a stop loss that moves with price, but in the profitable direction only. To create a trailing stop, either adjust the stop price with each new bar, or use the built-in trailing stop parameters in the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) function. Refer to the FAQ on implementing a [trailing stop loss](by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md) for information and examples.

Scaled exits

Scaled exits use multiple exit orders at varied price levels. When using tiered exit strategies, which progressively scale out of a position, ensure that the total quantity of all exit orders does not surpass the size of the initial entry position. Consult the FAQ on [multiple exits](by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md) for more information.

Moving a stop loss to breakeven

Adjusting a stop loss to the breakeven point once a specific condition is met can help in risk management. Details can be found in the FAQ on [moving stop losses to breakeven](by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md).

Adjusting position size based on stop loss

## How do I set an advanced stop-loss order? (cont. 1)

Modify the position size relative to the stop loss to maintain a constant risk percentage of total equity. For more insights, see the FAQ on [position sizing](by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md).

## How can I save the entry price in a strategy?

Scripts can access the entry price for a specific trade, or the average entry price for a position.

Average entry price

The [strategy.position_avg_price](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.position_avg_price) variable automatically updates to the average entry price of the current position. If the position consist of only one trade, the average price of the position is equal to the entry price of that single trade. If a strategy closes a market position that consists of multiple trades, trades are closed in the order they were opened, by default. Since the average price of the open position changes according to which positions are still open, be aware of the order in which trades are closed, and if necessary, configure it using the close_entries_rule parameter of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration function.

Specific entry price

The [strategy.opentrades.entry_price()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.opentrades.entry_price) function returns the entry price for a given trade ID. To find the entry price for the most recent open trade, and remembering that the trade indexes start at zero, use float entryPrice = strategy.opentrades.entry_price(strategy.opentrades - 1).
