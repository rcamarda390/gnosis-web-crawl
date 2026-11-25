---
title: "Strategies: ​“Trades” tab (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​“Trades” tab (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-8.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​“Trades” tab (cont. 1).

## ​“Trades” tab (cont. 1)

Users can specify which columns to display by selecting the “Column setup” icon above the list’s top-right edge. The adjacent “Download” icon enables users to download all available data for the list as a CSV file.

Note that:
- The downloaded CSV file for the list of trades contains data for all available columns, regardless of the display columns selected in the “Column setup” menu.
- If a strategy uses the default testing range, it preserves individual data for up to the latest 9000 trades. If the strategy uses a different testing range, enabling Deep Backtesting mode, it maintains individual trade data for all trades. This behavior affects the results available from the list of trades, any downloaded CSV files, and the built-in strategy.*() functions that retrieve [individual trade information](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). However, it does not affect the data displayed in the [“Metrics” tab](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) or accessed by other strategy.* built-ins. See the [trade limit](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section to learn more.

## ​“Properties” tab

When a script author [publishes](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) a strategy, the publication’s script page displays a compact version of the strategy report to demonstrate the script’s performance results for a specific dataset. The published report also includes an extra “Properties” tab, which displays details about the dataset, script inputs, and strategy properties that the author used while [preparing](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) the publication. The tab organizes this information into four collapsible sections:
- The “Date range” section shows the selected testing range and the overall available backtesting range.
- The “Symbol info” section displays the chart’s symbol, timeframe, type, point value, currency, and tick size. It also includes the chart’s specified precision setting.
- The “Strategy inputs” section lists the names and values of all the [inputs](https://www.tradingview.com/pine-script-docs/pine-script-docs/concepts/inputs/) available in the strategy’s “Settings/Inputs” tab. This section appears in the tab only if the script includes input*() calls or specifies a nonzero [calc_bars_count](by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md) argument in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement.
- The “Strategy properties” section provides an overview of the properties that the author specified in the script’s “Settings/Properties” tab, including the strategy’s initial capital, account currency, order size, leverage, pyramiding, commission, slippage, and other settings.

Note that:
- If users download performance data as an XLSX file from the strategy report below their charts, the exported data from that report also includes “Properties” tab data for reference.
