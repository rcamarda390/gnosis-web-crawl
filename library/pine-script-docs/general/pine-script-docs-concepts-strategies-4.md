---
title: "Strategies: ​“Metrics” tab (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​“Metrics” tab (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-5.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​“Metrics” tab (cont. 1).

## ​“Metrics” tab (cont. 1)

TipMost of the tables in the “Metrics” tab reveal a “Show description” icon next to a metric’s name when the user hovers over the metric’s row. Clicking that icon opens a Help Center article containing details about the metric’s calculations and meaning. Refer to the [Strategy report metrics](https://www.tradingview.com/support/folders/43000599093-strategy-report-metrics/) page in our Help Center for a list of these metrics and their corresponding articles.

#### Key stats

The “Key stats” section of the strategy report’s “Metrics” tab provides a quick overview of the strategy’s overall performance. The top of the section displays a few essential performance metrics, including the strategy’s total profit or loss, the [maximum drawdown](https://www.tradingview.com/support/solutions/43000681690/), the total number of profitable trades compared to the total number of closed trades, and the strategy’s [profit factor](https://www.tradingview.com/support/solutions/43000681698/).

The [“Performance” chart](https://www.tradingview.com/support/solutions/43000681735/) below these metrics optionally displays up to four plots to visualize equity growth and trade volatility:
- The “Cumulative PnL” baseline plot displays the cumulative change in the strategy’s equity across all closed trades, experessed as a currency amount or a percentage of the strategy’s initial capital.
- The “Buy and hold” plot displays the cumulative capital or percentage change in equity for a strategy that opens a single long trade and holds it throughout the entire trading period.
- The “Trades excursions” plot displays green and red columns representing the maximum unrealized profit and loss for each trade, expressed as a currency amount or a percentage of the trade’s size.
- The “Run-ups and drawdowns” plot displays green and red horizontal bars to highlight periods of run-up and drawdown in the strategy’s equity across the trading range.

## ​“Metrics” tab (cont. 2)

Users can specify the chart’s scale type, download or share an image of the chart, and expand or collapse the chart view by selecting the icons above the chart’s top-right edge.

Hovering over the points on the “Performance” chart anywhere above the “Run-ups and drawdowns” plot reveals a tooltip containing details for a specific trade, including the trade’s number, direction, and closing time. The tooltip also displays the values from the “Cumulative PnL”, “Buy and hold”, and “Trades excursions” plots, depending on which plots are active. When a user clicks the point highlighted by the tooltip, the main price chart automatically scrolls to the chart bar on which the corresponding trade closed, then displays that bar’s time in a temporary tooltip:

Note that:
- The main price chart automatically scrolls to a trade’s closing bar only if the strategy uses the default testing period. Selecting a different period from the “Testing period” menu at the top of the tab activates Deep Backtesting mode, which does not support scrolling the main chart from the report’s “Performance” chart.

Users can also hover over the horizontal bars in the “Run-ups and drawdowns” plot to view a separate tooltip containing the total run-up or drawdown for each displayed period:

#### Return details

The “Return details” section of the “Metrics” tab analyzes the strategy’s cumulative returns and compares them to a buy-and-hold benchmark. The “Overview” sub-tab in this section displays two graphs:
- The “Profit structure” graph on the left displays bars representing the strategy’s total profit, total loss, total commissions, open profit or loss, and the total net profit or loss.
- The “Benchmarking” graph displays the maximum, minimum, and current total return of the strategy compared to the buy-and-hold return values over the same testing range.
