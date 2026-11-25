---
title: "Strategies: Individual trade information (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Individual trade information (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-65.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-67.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Individual trade information (cont. 2).

## Individual trade information (cont. 2)

- [strategy.opentrades.profit_percent()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.opentrades.profit_percent) / [strategy.closedtrades.profit_percent()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.profit_percent)
- [strategy.opentrades.commission()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.opentrades.commission) / [strategy.closedtrades.commission()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.commission)
- [strategy.opentrades.max_runup()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.opentrades.max_runup) / [strategy.closedtrades.max_runup()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.max_runup)
- [strategy.opentrades.max_runup_percent()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.opentrades.max_runup_percent) / [strategy.closedtrades.max_runup_percent()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.max_runup_percent)
- [strategy.opentrades.max_drawdown()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.opentrades.max_drawdown) / [strategy.closedtrades.max_drawdown()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.max_drawdown)
- [strategy.opentrades.max_drawdown_percent()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.opentrades.max_drawdown_percent) / [strategy.closedtrades.max_drawdown_percent()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.max_drawdown_percent)
- [strategy.closedtrades.exit_id()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.exit_id)
- [strategy.closedtrades.exit_price()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.exit_price)

## Individual trade information (cont. 3)

- [strategy.closedtrades.exit_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.exit_time)
- [strategy.closedtrades.exit_bar_index()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.exit_bar_index)
- [strategy.closedtrades.exit_comment()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.exit_comment)

Note that:
- Most built-ins within these namespaces are functions. However, the strategy.opentrades.* namespace also features a unique variable: [strategy.opentrades.capital_held](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.opentrades.capital_held). Its value represents the amount of capital reserved by all open trades.
- Only the strategy.closedtrades.* namespace has .exit_*() functions that return information about exit orders.

All strategy.opentrades.*() and strategy.closedtrades.*() functions have a trade_num parameter, which accepts an “int” value representing the index of the open or closed trade. The index of the first open/closed trade is 0, and the last trade’s index is one less than the value of the [strategy.opentrades](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.opentrades)/[strategy.closedtrades](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.closedtrades) variable.

The following example places up to five long entry orders per position, each with a unique ID, and it calculates metrics for specific closed trades.
