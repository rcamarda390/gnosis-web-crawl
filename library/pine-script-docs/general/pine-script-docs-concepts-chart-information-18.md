---
title: "Chart information: Chart type and color"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Chart type and color."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-19.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Chart type and color.

## Chart type and color

Multiple built-in variables in the chart namespace hold “simple bool” values to indicate the type of chart on which the script runs. These variables can also indicate a requested chart dataset’s type when used in the expression argument of a request.*() function call:
- [chart.is_standard](https://www.tradingview.com/pine-script-reference/v6/#var_chart.is_standard): Stores true if the chart is any of the standard types, including [line charts](https://www.tradingview.com/support/solutions/43000745271/), [bar charts](https://www.tradingview.com/support/solutions/43000672403/), [candlestick charts](https://www.tradingview.com/support/solutions/43000745269/), and other chart types that use the instrument’s actual OHLC prices, as opposed to calculated prices. Otherwise, the value is false.
- [chart.is_heikinashi](https://www.tradingview.com/pine-script-reference/v6/#var_chart.is_heikinashi): Stores true if the chart type is [Heikin Ashi](https://www.tradingview.com/support/solutions/43000619436/), and false otherwise.
- [chart.is_linebreak](https://www.tradingview.com/pine-script-reference/v6/#var_chart.is_linebreak): Stores true if the chart type is [line break](https://www.tradingview.com/support/solutions/43000502273/), and false otherwise.
- [chart.is_pnf](https://www.tradingview.com/pine-script-reference/v6/#var_chart.is_pnf): Stores true if the chart type is [point & figure](https://www.tradingview.com/support/solutions/43000502276/), and false otherwise.
- [chart.is_kagi](https://www.tradingview.com/pine-script-reference/v6/#var_chart.is_kagi): Stores true if the chart type is [Kagi](https://www.tradingview.com/support/solutions/43000502272/), and false otherwise.
- [chart.is_range](https://www.tradingview.com/pine-script-reference/v6/#var_chart.is_range): Stores true if the chart type is [range](https://www.tradingview.com/support/solutions/43000474007/), and false otherwise.

## Chart type and color (cont. 1)

- [chart.is_renko](https://www.tradingview.com/pine-script-reference/v6/#var_chart.is_renko): Stores true if the chart type is [Renko](https://www.tradingview.com/support/solutions/43000502284/), and false otherwise.

These chart.is_* variables are typically useful when a script’s logic must respond differently on non-standard charts. For example, the following script demonstrates a simple [strategy](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) that places [market orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) to enter trades based on the crossing of two moving averages. On a non-standard chart, these orders can generate misleading results, because Pine’s [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) fills them at the chart’s calculated prices rather than using the instrument’s actual prices. To prevent such results, the script allows orders only on standard chart types by using [chart.is_standard](https://www.tradingview.com/pine-script-reference/v6/#var_chart.is_standard) in the conditions that control the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) commands. As shown below, if the script runs on a non-standard chart, it does not generate any orders or display performance data in the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md):
