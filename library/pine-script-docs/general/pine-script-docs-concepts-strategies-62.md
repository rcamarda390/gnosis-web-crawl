---
title: "Strategies: Using strategy information in scripts (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Using strategy information in scripts (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-61.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-63.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Using strategy information in scripts (cont. 3).

## Using strategy information in scripts (cont. 3)

Additionally, the namespace features multiple variables that store general trade information, such as the number of open and closed trades, the number of winning and losing trades, average trade profits, and maximum trade sizes:
- [strategy.opentrades](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.opentrades)
- [strategy.closedtrades](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.closedtrades)
- [strategy.wintrades](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.wintrades)
- [strategy.losstrades](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.losstrades)
- [strategy.eventrades](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.eventrades)
- [strategy.avg_trade](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.avg_trade) and [strategy.avg_trade_percent](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.avg_trade_percent)
- [strategy.avg_winning_trade](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.avg_winning_trade) and [strategy.avg_winning_trade_percent](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.avg_winning_trade_percent)
- [strategy.avg_losing_trade](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.avg_losing_trade) and [strategy.avg_losing_trade_percent](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.avg_losing_trade_percent)
- [strategy.max_contracts_held_all](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.max_contracts_held_all)
- [strategy.max_contracts_held_long](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.max_contracts_held_long)
- [strategy.max_contracts_held_short](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.max_contracts_held_short)

## Using strategy information in scripts (cont. 4)

Programmers can use these variables to display relevant strategy information on their charts, create customized trading logic based on strategy data, calculate custom performance metrics, and more.

The following example demonstrates a few simple use cases for these strategy.* variables. The script uses them in its order placement and display calculations. When the calculated rank value crosses above 10 and the [strategy.opentrades](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.opentrades) value is 0, the script calls the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command to place a “Buy” [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). On the following bar, where that order fills, the script calls [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) to create a [stop-loss](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) order at a user-specified percentage below the [strategy.position_avg_price](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.position_avg_price) value. If the rank crosses above 80 during the open trade, the script calls [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) to exit the position on the next bar.
