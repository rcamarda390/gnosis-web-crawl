---
title: "Strategies: Trade limit"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Trade limit."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-71.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-73.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Trade limit.

## Trade limit

By default, strategies preserve information for up to the latest 9000 trades. If a strategy simulates more than 9000 trades, it trims the information for the oldest closed trades and maintains data for only the most recent trades. Information for trimmed trades or their orders are not visible in the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) interface or any downloaded XLSX or CSV files. Likewise, the strategy.closedtrades.*() functions return [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) for all trimmed trades. However, if the strategy uses [Deep Backtesting](https://www.tradingview.com/support/solutions/43000666199/) mode, it maintains information for every closed trade and does not trim any orders from the report.

Programmers can retrieve the index of the oldest untrimmed trade, which corresponds to the oldest trade listed in the strategy report’s [“Trades” tab](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), by using the [strategy.closedtrades.first_index](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.closedtrades.first_index) variable. Scripts can use the index in strategy.closedtrades.*() calls to retrieve information for the oldest available closed trade. If the strategy simulates fewer than 9000 trades or runs in Deep Backtesting mode, the variable’s value is 0, representing the actual first trade in the simulation.

NoteDeep Backtesting mode only affects the testing range of results displayed in the strategy report. When using this mode, the strategy’s trade markers, [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md), [alerts](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md), and [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) are calculated using only the available chart data, regardless of the specified testing range.

## Trade limit (cont. 1)

To learn more about retrieving trade data using the strategy.closedtrades.*() built-ins, refer to the [Individual trade information](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section above.

[

Previous

#### Sessions](/pine-script-docs/concepts/sessions)[

Next

#### Strings](/pine-script-docs/concepts/strings)

## On this page[

- Introduction](#introduction)[
- A simple strategy example](#a-simple-strategy-example)[
- Applying a strategy to a chart](#applying-a-strategy-to-a-chart)[
- Strategy report](#strategy-report)[
- ​“Metrics” tab](#metrics-tab)[
- Key stats](#key-stats)[
- Return details](#return-details)[
- Trades analysis](#trades-analysis)[
- Equity run-ups and drawdowns](#equity-run-ups-and-drawdowns)[
- Capital efficiency](#capital-efficiency)[
- ​“Trades” tab](#trades-tab)[
- ​“Properties” tab](#properties-tab)[
- Broker emulator](#broker-emulator)[
- Adjusting historical bar detail](#adjusting-historical-bar-detail)[
- Orders and trades](#orders-and-trades)[
- Order types](#order-types)[
- Market orders](#market-orders)[
- Limit orders](#limit-orders)[
- Stop and stop-limit orders](#stop-and-stop-limit-orders)[
- Order placement and cancellation](#order-placement-and-cancellation)[
- strategy.entry()](#strategyentry)[
- Reversing positions](#reversing-positions)[
- Pyramiding](#pyramiding)[
- strategy.order()](#strategyorder)[
- strategy.exit()](#strategyexit)[
- Take-profit and stop-loss](#take-profit-and-stop-loss)[
- Partial and multi-level exits](#partial-and-multi-level-exits)[
- Trailing stops](#trailing-stops)[
- Exits for multiple entries](#exits-for-multiple-entries)[
- strategy.close() and strategy.close_all()](#strategyclose-and-strategyclose_all)[
- strategy.cancel() and strategy.cancel_all()](#strategycancel-and-strategycancel_all)[
- Position sizing](#position-sizing)[
- Closing a market position](#closing-a-market-position)[
- OCA groups](#oca-groups)[
- strategy.oca.cancel](#strategyocacancel)[
- strategy.oca.reduce](#strategyocareduce)[
- strategy.oca.none](#strategyocanone)[
- Currency](#currency)[
- Altering calculation behavior](#altering-calculation-behavior)[
- calc_on_every_tick](#calc_on_every_tick)[
- calc_on_order_fills](#calc_on_order_fills)[
- calc_on_every_history_tick](#calc_on_every_history_tick)[
