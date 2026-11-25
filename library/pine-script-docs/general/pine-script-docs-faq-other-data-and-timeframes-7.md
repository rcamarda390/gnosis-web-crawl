---
title: "Other data and timeframes: What happens if I plot a moving average from the 1H timeframe on a different timeframe?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other data and timeframes: What happens if I plot a moving average from the 1H timeframe on a different timeframe?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes-8.md
---

# Other data and timeframes

> Source: https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other data and timeframes: What happens if I plot a moving average from the 1H timeframe on a different timeframe?.

## What happens if I plot a moving average from the 1H timeframe on a different timeframe?

The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function can access data from a different context, such as a different symbol or timeframe. There are different considerations when accessing data from a timeframe higher or lower than the chart timeframe.

First, let’s consider an example of plotting data from a lower timeframe. The following script plots a 21-period [Exponential Moving Average](https://www.tradingview.com/support/solutions/43000592270-exponential-moving-average/) (EMA) derived from the 1-hour (1H) timeframe on any chart, irrespective of the timeframe of that chart:

```
//@version=6
indicator("1hr EMA", overlay = true)
plot(request.security(syminfo.tickerid, "60", ta.ema(close, 21)), color = color.orange)
```

Assuming that we run this script on a chart with a daily timeframe, we encounter the following problems:
- For each daily bar, the chart can plot only 1 of the 24 MA values theoretically available. The plot misses out the intraday fluctuations and trends that a 1H moving average (MA) is typically used to identify.
- The script above displays only the EMA value calculated for the final 1-hour bar of each day. In realtime, the plot displays the most recently known value.

Unlike [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security), the [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) function is intended for use on lower timeframes. It returns an [array](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) containing data from all available intrabars within a chart bar. See [this section](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) of the User Manual to learn more.

## What happens if I plot a moving average from the 1H timeframe on a different timeframe? (cont. 1)

We could rewrite the script to use [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf), but plotting a moving average from a lower timeframe is still not very practical.

A more logical approach is to plot MAs from a higher timeframe. This strategy shows broader market trends within the context of shorter-term price movements. For example, plotting a daily MA on a 1H chart provides insights into how intraday prices are trending relative to the longer-term daily average.

In the following example script, we plot the 21 EMA calculated at the 1H timeframe, but only when the chart’s timeframe is equal to or lower than 1H. We call the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function [in the recommended way](by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes.md) to avoid repainting.
