---
title: "Strategies"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-2.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies.

Using Pine Script® strategy scripts, users can test simulated trades on historical and realtime data, to backtest and forward test trading systems. Strategies are similar to indicators, but with added capabilities such as placing, modifying, and canceling simulated orders and analyzing their results. Scripts that use the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) function as their [declaration statement](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) gain access to the strategy.* namespace, which contains functions and variables for simulating orders and retrieving strategy information.

When a user applies a strategy that uses [order placement commands](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) to the chart, the strategy uses the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) to calculate simulated trades, and displays hypothetical performance results in a [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) in the chart’s bottom panel.

Strategies support [various types of orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) including market, limit, stop, and stop-limit orders, allowing programmers to simulate different trading scenarios. Strategy order commands can send alerts when [order fill events](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md) occur. An order fill event is triggered by the broker emulator when it executes a simulated order in realtime.

For a thorough exploration of strategy features, capabilities, and usage, refer to the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section in the User Manual.

## How can I turn my indicator into a strategy?

To convert an indicator to a strategy, begin by replacing the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration with the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration. This designates the script as a strategy.

Add [order placement commands](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) for simulating orders. Use logical conditions from the initial indicator to trigger the commands in the converted strategy.

The following example includes two scripts: an initial indicator script and a strategy script converted from the indicator. We use a simple RSI oscillator as a momentum indicator to gauge the direction of a market’s momentum, with values above 50 indicating an upward (bullish) trend and values below 50 signaling a downward (bearish) trend:

The initial indicator colors the plot line and the bars on the chart in a lime color when the RSI is greater than 50 and fuchsia when less than 50. We use [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) to plot triangles at the top and bottom of the oscillator on bars where the RSI crosses over or under the 50 level.

```
//@version=6
indicator("Example RSI indicator")
float rsi = ta.rsi(close, 14)
plot(rsi, "RSI", rsi >= 50 ? color.lime : color.fuchsia)
hline(50, "Middle line", linestyle = hline.style_solid)
plotshape(ta.crossover(rsi,  50), "Cross up",   shape.arrowup,   location.bottom, color.lime)
plotshape(ta.crossunder(rsi, 50), "Cross Down", shape.arrowdown, location.top,    color.fuchsia)
barcolor(rsi >= 50 ? color.lime : color.fuchsia)
```
