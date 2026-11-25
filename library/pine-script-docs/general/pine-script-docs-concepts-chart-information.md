---
title: "Chart information"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-2.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information.

##  Introduction

Scripts can retrieve multiple types of information about the current chart and its dataset by using a subset of [built-in variables](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md). The chart data that scripts can access using these variables includes the following:
- The available [prices and volume](by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md)
- The chart’s [timeframe](by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md)
- The dataset’s [session information](by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md)
- [Symbol information](by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md)
- [Time series information](by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md)
- The chart’s [type and color](by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md)

The following sections on this page list the variables that can access chart information, along with examples demonstrating how to use them. To learn more about all the built-in variables available in Pine Script®, refer to the [Built-ins](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) page in this manual and the “Variables” section of our [Reference Manual](https://www.tradingview.com/pine-script-reference/v6/).

##  Introduction (cont. 1)

NoteSeveral variables described on this page behave differently in data requests. For most of these variables, if a script uses them in the expression arguments of request.*() calls, or if the script is an indicator that includes a timeframe argument in its [declaration statement](by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md), they represent information from the requested dataset rather than the current chart. For example, if a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call includes "NASDAQ:AAPL" as its symbol argument, the value of the [syminfo.prefix](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.prefix) variable is "NASDAQ" inside that request’s context, regardless of the symbol used by the current chart. Likewise, the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value inside the request refers to the share price for NASDAQ:AAPL stock. See the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page to learn more.

## Prices and volume

Most chart datasets include OHLCV (open, high, low, close, and volume) values for each available bar. The chart displays the final values for each closed bar, and the developing values for an open realtime bar. See the section [The basics](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) in the [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) page to learn more about this behavior.

The variables that store final or developing OHLCV data for the current bar are as follows:
- [open](https://www.tradingview.com/pine-script-reference/v6/#var_open): Stores the current bar’s opening price. The value does not fluctuate while the bar is open.
- [high](https://www.tradingview.com/pine-script-reference/v6/#var_high): Stores the current bar’s highest price. If the bar is open, the value represents the bar’s highest price as of the current tick.
- [low](https://www.tradingview.com/pine-script-reference/v6/#var_low): Stores the current bar’s lowest price. If the bar is open, the value represents the bar’s lowest price as of the current tick.
- [close](https://www.tradingview.com/pine-script-reference/v6/#var_close): Stores the current bar’s final closing price, or the latest available price if the current bar is open.
- [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume): Stores the trading volume reported for the current bar. If the bar is open, the value represents the total volume accumulated from the bar’s opening tick to the current tick. The unit that the volume value uses varies by instrument. For example, the unit is typically shares for stocks, lots for Forex pairs, the base currency for cryptocurrency pairs, and contracts for futures and other derivatives.
