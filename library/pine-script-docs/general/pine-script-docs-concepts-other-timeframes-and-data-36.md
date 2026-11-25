---
title: "Other timeframes and data: Custom contexts"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Custom contexts."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-35.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-37.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Custom contexts.

## Custom contexts

Pine Script includes multiple ticker.*() functions that allow scripts to construct custom ticker IDs that specify additional settings for data requests when used as a symbol argument in [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) and [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf):
- [ticker.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.new) constructs a custom ticker ID from a specified prefix and ticker with additional session and adjustment settings.
- [ticker.modify()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.modify) constructs a modified form of a specified tickerid with additional session and adjustment settings.
- [ticker.heikinashi()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.heikinashi), [ticker.renko()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.renko), [ticker.pointfigure()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.pointfigure), [ticker.kagi()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.kagi), and [ticker.linebreak()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.linebreak) construct a modified form a symbol with [non-standard chart](by-subject/pine-script-docs/general/pine-script-docs-concepts-non-standard-charts-data.md) settings.
- [ticker.inherit()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.inherit) constructs a new ticker ID for a symbol with additional parameters inherited from the from_tickerid specified in the function call, allowing scripts to request the symbol data with the same modifiers as the from_tickerid, including session, dividend adjustment, currency conversion, non-standard chart type, back-adjustment, settlement-as-close, etc.

## Custom contexts (cont. 1)

- [ticker.standard()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.standard) constructs a standard ticker ID representing the symbol without additional modifiers.

Let’s explore some practical examples of applying ticker.*() functions to request data from custom contexts.

Suppose we want to include dividend adjustment in a stock symbol’s prices without enabling the “Adjust data for dividends” option in the “Symbol” section of the chart’s settings. We can achieve this in a script by constructing a custom ticker ID for the instrument using [ticker.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.new) or [ticker.modify()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.modify) with an adjustment value of [adjustment.dividends](https://www.tradingview.com/pine-script-reference/v6/#var_adjustment.dividends).

This script creates an adjustedTickerID using [ticker.modify()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.modify), uses that ticker ID as the symbol in [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to retrieve a [tuple](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) of adjusted price values, then uses [plotcandle()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotcandle) to plot the result as candles on the chart. It also highlights the background of bars where the requested prices differ from the prices without dividend adjustment.

As we see on the “NYSE:XOM” chart below, enabling dividend adjustment results in different historical values before the date of the latest dividend:
