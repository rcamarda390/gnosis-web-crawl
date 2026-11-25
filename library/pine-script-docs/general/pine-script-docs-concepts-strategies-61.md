---
title: "Strategies: Margin and leverage (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Margin and leverage (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-60.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-62.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Margin and leverage (cont. 4).

## Margin and leverage (cont. 4)

```

Money spent: 682438 * 4.43 = 3023200.34

MVS: 682438 * 3.9 = 2661508.2

Open Profit: −361692.14

Equity: 1000000 + 0 − 361692.14 = 638307.86

Margin Ratio: 25 / 100 = 0.25

Margin: 2661508.2 * 0.25 = 665377.05

Available Funds: 638307.86 - 665377.05 = -27069.19

Money Lost: -27069.19 / 0.25 = -108276.76

Cover Amount: TRUNCATE(-108276.76 / 3.9) = TRUNCATE(-27763.27) = -27763

Margin Call Size: -27763 * 4 = - 111052
```

TipProgrammers can use the [strategy.margin_liquidation_price](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.margin_liquidation_price) variable to retrieve the current price level at which the broker emulator will trigger a margin call event and forcibly liquidate part or all of an open position if the market price reaches it. For more information about how margin and leverage work in strategies, as well as details on how to calculate the liquidation price, refer to the [How to simulate trading with leverage in Pine Script](https://www.tradingview.com/support/solutions/43000717375/) article in our Help Center.

## Using strategy information in scripts

Numerous built-ins within the strategy.* namespace and its sub-namespaces provide convenient solutions for programmers to use a strategy’s trade and performance information, including data shown in the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), directly within their code’s logic and calculations.

## Using strategy information in scripts (cont. 1)

Several strategy.* variables store essential information about a strategy, including its starting capital, equity, profits and losses, run-up and drawdown, and open position:
- [strategy.account_currency](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.account_currency)
- [strategy.initial_capital](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.initial_capital)
- [strategy.equity](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.equity)
- [strategy.netprofit](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.netprofit) and [strategy.netprofit_percent](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.netprofit_percent)
- [strategy.grossprofit](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.grossprofit) and [strategy.grossprofit_percent](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.grossprofit_percent)
- [strategy.grossloss](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.grossloss) and [strategy.grossloss_percent](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.grossloss_percent)
- [strategy.openprofit](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.openprofit) and [strategy.openprofit_percent](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.openprofit_percent)
- [strategy.max_runup](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.max_runup) and [strategy.max_runup_percent](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.max_runup_percent)
- [strategy.max_drawdown](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.max_drawdown) and [strategy.max_drawdown_percent](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.max_drawdown_percent)
- [strategy.position_size](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.position_size)

## Using strategy information in scripts (cont. 2)

- [strategy.position_avg_price](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.position_avg_price)
- [strategy.position_entry_name](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.position_entry_name)
