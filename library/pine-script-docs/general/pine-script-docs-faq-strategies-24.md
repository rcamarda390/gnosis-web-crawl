---
title: "Strategies: How can I add a time delay between orders?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: How can I add a time delay between orders?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-23.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-25.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: How can I add a time delay between orders?.

## How can I add a time delay between orders?

Adding a time delay between orders can help to prevent too many trades in a short time. Strategies can also prevent trading for a time after a series of losses. Here’s how to set up a time delay between orders:
- Define the delay duration, whether in time units (minutes, hours, days) or a number of bars. For time-based delays, convert the chosen time unit into milliseconds, because Pine [time variables](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) use milliseconds.
- Check the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) or [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) of the last trade using [strategy.closedtrades.exit_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.exit_time) or [strategy.closedtrades.exit_bar_index()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.exit_bar_index).
- If the difference between the current bar time or bar_index and that of the last trade’s exit exceeds the delay duration, set a boolean flag to allow new orders. Make sure to include the flag in the strategy entry conditions.

The following example script provides two methods for delaying orders: a time-based delay or a specified number of bars. The strategy creates a long entry order when either the time of a bar or its bar_index exceeds the set delay from the last active trade bar. No other conditions are used for entry in this demonstration, but users can add their own logic to these conditions.

To keep the chart clean, the script calls the [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) function to close active trades after they have been open for 10 bars. The script uses background shading, labels and arrows to illustrate the trade entries and exits.
