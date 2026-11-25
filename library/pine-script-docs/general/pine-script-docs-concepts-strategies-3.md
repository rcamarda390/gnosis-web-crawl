---
title: "Strategies: Strategy report (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Strategy report (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-4.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Strategy report (cont. 1).

## Strategy report (cont. 1)

The additional items next to the “Metrics” and “Trades” icons at the top of the strategy report provide quick options where users can customize the testing period and enable [Deep Backtesting](https://www.tradingview.com/support/solutions/43000666199-what-is-deep-backtesting/) mode, set the strategy’s initial capital and [account currency](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), control the level of [historical bar detail](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) in the simulation, and adjust the script’s [execution settings](https://www.tradingview.com/support/solutions/43000786178/), respectively:

When a script author [publishes](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) a strategy, the publication’s script page includes a compact version of the strategy report that displays hypothetical performance results from running the script with specific properties on the published chart. The publication’s report contains similar information to the report displayed below a user’s chart. It also contains an additional [“Properties” tab](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), which displays the input values and properties that the author used while preparing the publication.

## ​“Metrics” tab

The [“Metrics”](https://www.tradingview.com/support/solutions/43000681735/) tab of the strategy report provides a detailed summary of a strategy’s performance over a sequence of simulated trades. It organizes the performance details into five main sections:
- [Key stats](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md): Displays key overall performance metrics, as well as a chart that plots the series of cumulative equity changes and other overall performance values.
- [Return details](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md): Displays graphs and tables for inspecting the strategy’s overall returns and costs, the strategy’s profitability and potential relative to a buy-and-hold system, and the strategy’s risk-adjusted performance ratios.
- [Trades analysis](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md): Displays graphs to represent the distribution of trade outcomes, as well as tables containing key trade-wise performance metrics.
- [Equity run-ups and drawdowns](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md): Displays graphs and tables with essential information about the strategy’s positive and negative equity fluctuations.
- [Capital efficiency](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md): Displays overall metrics relating to the strategy’s capital and margin at the top, as well as a chart and tables containing details about the strategy’s capital usage, margin usage, overall returns, and margin calls.

Some of the tables in this tab contain “All”, “Long”, and “Short” columns. The “All” column shows the performance metrics for all simulated trades. The “Long” and “Short” columns show relevant metrics separately for long and short trades.

The following sections explain the types of information that each part of the “Metrics” tab contains and how it displays the data.
