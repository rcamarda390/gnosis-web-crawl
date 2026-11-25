---
title: "Strategies: ​“Metrics” tab (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​“Metrics” tab (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-7.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​“Metrics” tab (cont. 5).

## ​“Metrics” tab (cont. 5)

The “Capital efficiency” section of the “Metrics” tab evaluates how the strategy uses its simulated funds and available [margin](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). The “Overview” sub-tab contains a “Margin usage” chart that displays the amount of margin used on each trade in order, expressed as a currency amount or a percentage of the strategy’s available funds. The sub-tab also shows the strategy’s compound annual growth rate (CAGR), the minimum account size required to avoid a margin call, the overall return on the initial capital, and the total number of margin call events:

The other sub-tabs in this section contain detailed information about the strategy’s capital and margin usage for all trades, all long trades, and all short trades:
- The “Capital usage” tab displays the strategy’s CAGR, the overall return based on the initial capital, the minimum account size, the overall return based on the minimum account size, and the net profit or loss as a percentage of the largest loss.
- The “Margin usage” tab displays the average margin per trade, the maximum margin used on a trade, the average profit per unit of margin, the total number of margin calls, and the total trade volume liquidated by all margin calls.

## ​“Trades” tab

The [“Trades”](https://www.tradingview.com/support/solutions/43000681737) tab of the strategy report lists the strategy’s simulated trades in ascending or descending order by time. The list includes two columns that are always active by default: “Trade number” and “Type”. The “Trade number” column lists each trade’s number and direction. Users can change the sorting order of the list’s items by clicking on the “Trade number” column heading. The list is sorted in descending order by default. The “Type” column contains fields for each trade’s entry and exit order. If the strategy is not running in [Deep Backtesting](https://www.tradingview.com/support/solutions/43000666199-what-is-deep-backtesting/) mode, hovering the mouse over either field in a listed item reveals a “Show on chart” icon, which users can click to scroll the main chart to the trade’s entry or exit bar.

The list optionally includes any of the following additional columns, depending on the user’s selections:
- “Date and time”: Shows the entry and exit date and time for each trade.
- “Signal”: Shows the name or comment assigned to each trade’s entry and exit orders.
- “Price”: Shows each trade’s entry and exit price in the instrument’s quoted currency.
- “Size”: Shows each trade’s size, expressed as a number of contracts/lots/shares/units and a quantity of the strategy’s account currency.
- “Return”: Shows each trade’s net return as a percentage of the trade’s size.
- “Favorable excursion”: Shows each trade’s maximum unrealized profit as a currency amount and a percentage of the trade’s size.
- “Adverse excursion”: Shows each trade’s maximum unrealized loss as a currency amount and a percentage of the trade’s size.
- “Cumulative PnL”: Shows the strategy’s total profit or loss at the time of each trade, expressed as a currency amount and a percentage of the strategy’s initial capital.
- “Duration (bars)”: Shows the number of bars for which each trade remained open.
