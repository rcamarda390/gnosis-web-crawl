---
title: "Strategies: How can I calculate custom statistics in a strategy?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: How can I calculate custom statistics in a strategy?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-25.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-27.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: How can I calculate custom statistics in a strategy?.

## How can I calculate custom statistics in a strategy?

To track metrics other than the default metrics that the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) tracks, strategies can calculate custom statistics. These calculations might need to detect order executions, track closed trades, monitor entries into trades, and assess whether a trade is active. Changes in [built-in variables](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) such as [strategy.opentrades](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.opentrades) and [strategy.closedtrades](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.closedtrades) can track the execution of orders.

The following example script uses a moving average crossover strategy to generate orders. It calculates custom metrics, including the price risk at entry, average position size, and the average percentage of bars involved in trades across the dataset, and plots the custom metrics and some built-in variables to the Data Window. Users can view the history of values plotted in the Data Window by moving the cursor over any bar. In contrast, the strategy report summarizes data over the entire testing period.
