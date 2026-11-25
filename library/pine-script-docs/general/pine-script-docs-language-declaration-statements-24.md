---
title: "Declaration statements: ​margin_long​ and ​margin_short​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​margin_long​ and ​margin_short​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-23.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-25.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​margin_long​ and ​margin_short​.

## ​margin_long​ and ​margin_short​

The margin_long and margin_short parameters of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement specify the default margin requirements for the strategy’s long and short positions, respectively. The strategy automatically converts the values of these parameters to leverage values, then uses the results to set the default values for the “Long leverage” and “Short leverage” inputs in the “Settings/Properties” tab.

Margin is the percentage of a position’s value that the simulated account must retain in its balance as collateral for the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) to cover the rest of the position. It is the inverse of leverage. For example, if the margin requirement for a long position is 50%, the strategy must maintain sufficient funds to cover half of the open position. This level of margin means that the strategy’s leverage is 2:1. In other words, the strategy can risk up to twice its available balance on a simulated trade.

The default margin_long and margin_short arguments are 100, meaning that the strategy must cover 100% of each long and short position using its simulated account balance. When using these arguments, the “Long leverage” and “Short leverage” inputs show a default value of 1, because 100% margin is equivalent to 1:1 leverage.

## ​margin_long​ and ​margin_short​ (cont. 1)

If a strategy’s available funds drop below the required margin percentage, the broker emulator triggers a margin call event, which forcibly liquidates part or all of the simulated position to cover the loss. See the [Margin and leverage](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section of the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page to learn more about this behavior. For detailed information about how margin and leverage work in Pine, refer to the [How to simulate trading with leverage in Pine Script](https://www.tradingview.com/support/solutions/43000717375-how-to-simulate-trading-with-leverage-in-pine-script/) article in our Help Center.

NoticeIf a strategy’s long or short margin percentage is zero, it effectively has infinite leverage. It can open and maintain positions of any size, regardless of its simulated account balance. This behavior can cause extremely misleading results, because real-world brokers require traders to fund at least part of their positions. Therefore, we do not recommend using a value of 0 as the margin_long or margin_short argument.

## ​risk_free_rate​

The risk_free_rate parameter of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement specifies the annual percentage return of a hypothetical risk-free investment. The strategy uses the specified risk-free rate to calculate the [Sharpe ratio](https://www.tradingview.com/support/solutions/43000681694-risk-performance-ratios-sharpe-ratio/) and [Sortino ratio](https://www.tradingview.com/support/solutions/43000681697-risk-performance-ratios-sortino-ratio/) metrics displayed in the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). The default value is 2, meaning that these metrics assess the strategy’s risk-adjusted returns relative to a hypothetical 2% risk-free rate.

NoteUsers cannot adjust the risk-free rate from the “Settings/Properties” tab. The only way to change the value is by specifying a risk_free_rate argument in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) statement.
