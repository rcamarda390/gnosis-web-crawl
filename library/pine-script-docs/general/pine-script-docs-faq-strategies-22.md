---
title: "Strategies: Why did my trade results change dramatically overnight?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Why did my trade results change dramatically overnight?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-21.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-23.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Why did my trade results change dramatically overnight?.

## Why did my trade results change dramatically overnight?

Strategy results can vary over time depending on where the historical data starts. The starting point of the data set aligns with the start of the nearest day, week, month or year, depending on the chart timeframe. Additionally, different TradingView plans provide access to varying amounts of historical bars. Refer to the User Manual entry on [starting points](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md) for a discussion of these factors.

For strategies, this means the historical results seen today might change as the dataset’s starting point moves. This can lead to a natural [repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md) of strategy results over time. To reduce the effect of these changes on backtesting, follow these tips:

Export strategy results

Regularly [exporting strategy results](https://www.tradingview.com/support/solutions/43000613680-how-to-export-strategy-data/) to a file maintains a record of performance over time despite changes in historical data. Use the “Download data as XLSX” option from the context menu in the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) to export all the available report data. Alternatively, use the “Download” button in the upper-right corner of the panel’s “Trades” tab to export only the list of trades data as a comma-separated values (CSV) file.

Use Deep Backtesting

Users with [Premium and higher plans](https://www.tradingview.com/pricing/) have access to the [Deep Backtesting](https://www.tradingview.com/support/folders/43000584695/) feature, which provides results from the entire available dataset of a symbol. Deep Backtesting results are displayed in the strategy report but are not visible on the chart.

Use Bar Replay

Use the Bar Replay feature on the first chart bar to extend the dataset backward, allowing a strategy to run on an additional full dataset prior to the current range. This process can be repeated a few times to analyze multiple datasets.

## Why is backtesting on Heikin Ashi and other non-standard charts not recommended?

Non-standard charts like [Heikin Ashi](https://www.tradingview.com/support/solutions/43000619436-heikin-ashi/), [Renko](https://www.tradingview.com/support/solutions/43000502284-renko-charts/), [Line Break](https://www.tradingview.com/support/solutions/43000502273-line-break-charts/), [Kagi](https://www.tradingview.com/support/solutions/43000502272-kagi-charts/), [Point & Figure](https://www.tradingview.com/support/solutions/43000502276-point-and-figure-pnf-charts/), and [Range Charts](https://www.tradingview.com/support/solutions/43000474007-what-s-range-interval-and-how-do-i-select-it/) offer unique perspectives on price action. However, these chart types are not suited for [strategy backtesting](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) or automated trading systems execution, because the prices and time intervals do not match market prices and times.

[Renko](https://www.tradingview.com/support/solutions/43000502284-renko-charts/), [Line Break](https://www.tradingview.com/support/solutions/43000502273-line-break-charts/), [Kagi](https://www.tradingview.com/support/solutions/43000502272-kagi-charts/), [Point & Figure](https://www.tradingview.com/support/solutions/43000502276-point-and-figure-pnf-charts/), and [Range Charts](https://www.tradingview.com/support/solutions/43000474007-what-s-range-interval-and-how-do-i-select-it/) simplify price action, losing some price detail. [Heikin Ashi](https://www.tradingview.com/support/solutions/43000619436-heikin-ashi/) charts calculate synthetic prices for each bar’s [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) (OHLC) values based on averages.
