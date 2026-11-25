---
title: "Strategies: Currency (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Currency (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-41.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-43.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Currency (cont. 1).

## Currency (cont. 1)

If a strategy script uses an account currency that differs from the chart’s currency, it uses the previous daily value of a corresponding currency pair from the most popular exchange to determine the conversion rate for all necessary calculations. If no available exchange provides the conversion rate directly, the strategy uses a [spread](https://www.tradingview.com/support/solutions/43000502298-spread-charts/) to calculate the rate. The strategy multiplies all monetary values, such as simulated profits and losses, by the retrieved rate to express them in the account currency. Likewise, it inverts the rate to convert values in the account currency to prices in the quoted currency. To retrieve the rate that the strategy uses for currency conversion, call the [request.currency_rate()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.currency_rate) function with [syminfo.currency](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.currency) as the from argument and [strategy.account_currency](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.account_currency) as the to argument.

TipProgrammers can also directly convert values expressed in a strategy’s account currency to the chart’s currency, and vice versa, by using the [strategy.convert_to_symbol()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.convert_to_symbol) and [strategy.convert_to_account()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.convert_to_account) functions.

The following example demonstrates how currency conversion affects a strategy’s monetary values, and how conversion rate calculations in a strategy match the calculations used by the request.*() functions.

## Currency (cont. 2)

On each of the latest 500 bars, the strategy below places an entry market order with the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command, then places a [take-profit](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) and [stop-loss](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) order one tick away from the entry price using the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) command. Each entry order uses the size 1.0 / syminfo.mintick. Therefore, the resulting profit or loss from each trade is [syminfo.pointvalue](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.pointvalue) units of chart currency per tick. We included [currency.EUR](https://www.tradingview.com/pine-script-reference/v6/#const_currency.EUR) as the currency argument in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement, causing the strategy to convert necessary values to Euros by default.

The script calculates the absolute one-bar change in the ratio of the strategy’s net profit to the symbol’s point value to derive the value of one unit of the chart’s currency in Euros. It plots the result alongside the value returned by a [request.currency_rate()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.currency_rate) call that uses [syminfo.currency](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.currency) and [strategy.account_currency](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.account_currency) as the from and to arguments. As shown on the chart below, both plots show the same values, confirming that the strategy and the data request use the same daily conversion rate in their calculations:
