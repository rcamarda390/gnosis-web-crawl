---
title: "Strategies: How can I set a time-based condition to close out a position? (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: How can I set a time-based condition to close out a position? (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-19.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: How can I set a time-based condition to close out a position? (cont. 2).

## How can I set a time-based condition to close out a position? (cont. 2)

Note that:
- The script uses either the time of the bar’s close using the [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) variable, or the current time from the [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow) variable (if the strategy uses the [calc_on_every_tick](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) parameter).
- The script uses the [built-in](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) functions [strategy.opentrades.entry_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.opentrades.entry_time) and [strategy.opentrades.entry_id()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.opentrades.entry_id) to measure trade duration and identify individual trades.
- The [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) function uses the immediately argument to simulate trades at the end of the bar that exceeds the timer, rather than waiting for the opening of the next bar. Consequently, when a 120-second timeout is applied and the script runs on a 1-minute chart, it gives the appearance that trades last exactly two bars.

## How can I configure a bracket order with a specific risk-to-reward (R:R) ratio?

To create a bracket order, define a stop-loss and a take-profit order using a single [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call. To apply a specific risk-to-reward ratio, calculate the distance between the entry point and the stop-loss level. This stop distance represents the “risk”. Then place the take-profit order a certain multiple of the stop distance away. The distance to the take-profit order represents the “reward”, and the ratio between them is the risk:reward (R:R) ratio.

The following example script simulates long and short trades using inputs to define the stop distance in ticks and the R:R ratio. The loss parameter of the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) function is simply the stop distance. The profit parameter is the stop distance multiplied by the R:R ratio. The script fills the areas between the entry and stop-loss points, and between the entry and take-profit points, to illustrate the risk and reward.
