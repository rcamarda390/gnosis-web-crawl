---
title: "Strategies: Closing a market position (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Closing a market position (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-37.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-39.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Closing a market position (cont. 2).

## Closing a market position (cont. 2)

The market order from the script’s [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) call is for 10 units because it links to the open trade with the “Buy2” entry ID. A user might expect this strategy to close that trade completely when the order executes. However, the [“Trades” tab](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) in the strategy report shows that five units of the order close the “Buy1” trade first because it is the oldest, and the remaining five units close half of the “Buy2” trade. Then, the “bracket” orders from the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call close the rest of the position later:

Note that:
- If we included close_entries_rule = "ANY" in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement, the market order from the [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) call would close the open trade with the “Buy2” entry ID first, and then the “bracket” orders from the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call would close the trade with the “Buy1” entry ID.

## OCA groups

One-Cancels-All (OCA) groups allow a strategy to fully or partially cancel specific orders when the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) executes another order from the same group. To assign an order to an OCA group, include an oca_name argument in the call to the [order placement command](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). The [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) and [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) commands also allow programmers to specify an OCA type, which defines whether a strategy [cancels](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), [reduces](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), or [does not modify](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) the order after executing other orders.

NoteAll order placement commands that issue orders for the same OCA group must specify the same group name and OCA type. If two commands have the same oca_name value but different oca_type values, the strategy considers them to be from two distinct groups. In other words, an OCA group cannot mix the [strategy.oca.cancel](https://www.tradingview.com/pine-script-reference/v6/#const_strategy.oca.cancel), [strategy.oca.reduce](https://www.tradingview.com/pine-script-reference/v6/#const_strategy.oca.reduce), and [strategy.oca.none](https://www.tradingview.com/pine-script-reference/v6/#const_strategy.oca.none) OCA types.
