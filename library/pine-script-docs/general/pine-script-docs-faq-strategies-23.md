---
title: "Strategies: Why is backtesting on Heikin Ashi and other non-standard charts not recommended? (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Why is backtesting on Heikin Ashi and other non-standard charts not recommended? (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-22.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-24.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Why is backtesting on Heikin Ashi and other non-standard charts not recommended? (cont. 1).

## Why is backtesting on Heikin Ashi and other non-standard charts not recommended? (cont. 1)

Further, all non-standard chart types with the exception of [Heikin Ashi](https://www.tradingview.com/support/solutions/43000619436-heikin-ashi/) charts form new price units based on price movement only and omit the element of time.

Both the distortion of price data and the omission of time in non-standard charts lead to unrealistic and potentially misleading backtesting results.

Programmers can specify the fill_orders_on_standard_ohlc parameter of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration, which causes the strategy to calculate on standard chart data even if the current view is of Heikin Ashi candles. The user can do the same thing by by enabling the “Fill orders on standard OHLC” option in the strategy’s [properties](https://www.tradingview.com/support/solutions/43000628599). This option has no effect on other non-standard chart types, because they use non-standard time as well as price.

For a more detailed analysis of how non-standard chart types affect strategy results, refer to [this script](https://www.tradingview.com/script/q9laJNG9-Backtesting-on-Non-Standard-Charts-Caution-PineCoders-FAQ/) from the [PineCoders](https://www.tradingview.com/u/PineCoders/) account.

## How can I backtest deeper into history?

Different TradingView [plans](https://www.tradingview.com/pricing/) give access to different amounts of historical information. To conduct more comprehensive backtesting in Pine Script, exploring further into an asset’s historical data, use Bar Replay or Deep Backtesting.

Bar Replay

Starting the [Bar Replay](https://www.tradingview.com/support/solutions/43000712747-what-is-bar-replay/) from the first chart bar in history effectively rolls back the dataset to an earlier point in time. Each iteration of the bar replay extends the dataset further back, offering analysis of multiple historical datasets. However, there is a limit to the number of times this process can be repeated. This method has the added benefit of visualizing the strategy’s performance directly on the chart, which can be insightful for understanding trade entries, exits, and behavior during specific historical market conditions.

Deep Backtesting

For TradingView users with [Premium and higher plans](https://www.tradingview.com/pricing/), the [Deep Backtesting](https://www.tradingview.com/support/folders/43000584695/) mode can execute the strategy across all historical data available for the selected symbol. The results from Deep Backtesting mode are displayed only in the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), and the trade markers from using this mode are not visible on the chart; the trades shown on the chart are always calculated without Deep Backtesting. The strategy report results from Deep Backtesting mode might be different from the results in regular mode for the same chart and strategy, as explained in [this Help Center article](https://www.tradingview.com/support/solutions/43000666266/).

## How can I backtest multiple symbols?

Each Pine Script strategy runs on one dataset at a time. To evaluate a strategy across various markets or instruments:
- Apply the strategy to the chart and then switch the chart to the desired symbol.
- Use TradingView’s watchlist feature to organize and quickly access different symbols.
- Export the results from the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) and use external tools such as spreadsheet software to compare the performance of a strategy on different symbols.

## Can my strategy script place orders with TradingView brokers?

Pine Script strategies and indicators cannot directly place orders on exchanges. Traders can use external tools or platforms that can interpret alert signals from Pine scripts using [webhooks](https://www.tradingview.com/support/solutions/43000529348-about-webhooks/) and execute trades accordingly.
