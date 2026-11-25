---
title: "Strategies: Can I connect my strategies to my paper trading account?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Can I connect my strategies to my paper trading account?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-28.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-30.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Can I connect my strategies to my paper trading account?.

## Can I connect my strategies to my paper trading account?

Pine Script does not support placing orders using the brokers integrated via the Trading Panel, or using TradingView’s built-in [paper trading account](https://www.tradingview.com/support/solutions/43000516466-paper-trading-main-functionality/). The strategy report closely mimics a paper trading account by simulating orders and tracking theoretical positions and capital in a risk-free environment.

Strategies can customize [order fill alerts](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) to include detailed results and performance metrics in the alert strings, providing a record of the strategy’s theoretical fills and overall performance in realtime.

TipWhen configuring alerts for forward testing, it is often helpful to restrict the strategy’s logic to remove the effects of historical trades by using a [date filter](by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md) set to today’s date.

## Why are no trades executed after I add the strategy to the chart?

The [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), which displays a strategy’s simulated trading results, becomes available when at least one strategy script is active (loaded and visible) on the chart. If a strategy that is running on the chart does not place any orders, the panel displays a message to inform the user that no trade data is available.

If a valid script that uses the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement is running but is not placing any orders, consider the following potential problems and their solutions:

Lack of order placement commands

The strategy must use either the [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) or [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) order [placement commands](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) to place orders. Add [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) messages and review the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) to check whether the conditions to run those commands are met.

Insufficient capital

Verify that the strategy has enough initial capital to cover the position sizes it attempts to open. Remember, the cost of entering a futures contract position is the chart price multiplied by the [syminfo.pointvalue](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.pointvalue), which can be significantly greater than the chart price. For a quick fix, increase the initial capital to a very high value in the strategy’s “Settings/Properties” tab.

Runtime errors

Check for runtime errors indicated by a red exclamation mark on the chart pane next to the script’s title. Resolve any issues by correcting the script as necessary.

## Why are no trades executed after I add the strategy to the chart? (cont. 1)

By contrast, if a strategy produces too few trades, or executes over too short a duration, there might not be enough information to populate the full strategy report. In that case, the strategy report panel can generate a portion of its results, but some report sections might display no results for certain metrics or show the message “Not enough data to display” in place of certain visuals. To address this problem, adjust the chosen dataset, testing range, and strategy configuration to ensure that the strategy produces a reasonable number of simulated trades to assess its hypothetical performance (ideally 100 trades or more).

For more detailed guidance on this topic and troubleshooting tips, refer to the Help Center article [I’ve successfully added a strategy to my chart, but it doesn’t generate orders](https://www.tradingview.com/support/solutions/43000478450-i-ve-successfully-added-a-strategy-to-my-chart-but-it-doesn-t-generate-orders/).
