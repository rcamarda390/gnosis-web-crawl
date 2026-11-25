---
title: "Strategies: Applying a strategy to a chart"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Applying a strategy to a chart."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-3.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Applying a strategy to a chart.

## Applying a strategy to a chart

To test a strategy, add it to the chart. Select a built-in, published, or personal strategy from the “Indicators, metrics, and strategies” menu, or write a custom strategy in the Pine Editor and select the “Add to chart” button from the editor’s options:

The script plots trade markers on the bars in the main chart pane and displays a detailed strategy report within a separate tab in the chart’s bottom panel:

See the [Strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section below to learn how to read and interpret the performance data displayed by this tab.

Notice

The performance results from a strategy applied to non-standard charts ([Heikin Ashi](https://www.tradingview.com/support/solutions/43000619436), [Renko](https://www.tradingview.com/support/solutions/43000502284), [line break](https://www.tradingview.com/support/solutions/43000502273), [Kagi](https://www.tradingview.com/support/solutions/43000502272), [point & figure](https://www.tradingview.com/support/solutions/43000502276), and [range](https://www.tradingview.com/support/solutions/43000474007)) do not reflect actual market conditions by default. The strategy simulates trades using the chart’s synthetic prices, which do not represent real-world market prices. Consequently, running a strategy on a non-standard chart typically produces unrealistic results.

Therefore, we strongly recommend using standard chart types when testing strategies. Alternatively, on Heikin Ashi charts, users can simulate order fills using actual prices by selecting the “Standard bars” option from the “Heikin Ashi mode” input in the script’s “Settings/Properties” tab. Programmers can specify that a strategy uses this behavior by default by including fill_orders_on_standard_ohlc = true in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement.

## Strategy report

The strategy report visualizes the hypothetical trading performance of a simulated strategy. The report automatically appears within a tab in the chart’s bottom pannel if at least one strategy script is active on the chart. The report displays performance results for only one strategy at a time. If two or more strategies are active on the chart, users can specify which strategy to analyze by selecting its name from the context menu opened by the dropdown arrow in the tab’s header:

After the selected script executes across the chart’s data, the strategy report populates two main sub-tabs with relevant data from the strategy simulation:
- The [“Metrics” tab](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) provdes a detailed summary of the strategy’s performance. The sections in the tab include a time-series chart for analyzing trade activity and equity growth, multiple graphs for analyzing essential performance data, and several useful metrics for assessing the strategy’s long, short, and overall trading performance.
- The [“Trades” tab](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) displays a list of the strategy’s simulated trades in chronological order. The items in the list show essential information about each trade, including the trade’s number and direction, the entry and exit prices, and multiple trade-wise performance metrics.

Users can switch between these sub-tabs by selecting the icons in the top-left corner of the strategy report.

TipUsers can also download all applicable data that populates these sub-tabs by selecting the “Download data as XLSX” option in the context menu.
