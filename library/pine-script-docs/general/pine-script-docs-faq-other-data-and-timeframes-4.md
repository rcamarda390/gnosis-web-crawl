---
title: "Other data and timeframes: Lower timeframes"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other data and timeframes: Lower timeframes."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes-5.md
---

# Other data and timeframes

> Source: https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other data and timeframes: Lower timeframes.

## Lower timeframes

Although the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function is intended to operate on timeframes greater than or equal to the chart timeframe, it can request data from a [lower timeframe](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) (LTF), with limitations. When accessing data from a LTF, the function evaluates the given expression in the LTF context and returns the result from a single LTF bar per chart bar. The specific LTF bar returned depends on the [lookahead](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) parameter:
- [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#const_barmerge.lookahead_on) returns the first intrabar of the period historically, but the last intrabar in realtime.
- [barmerge.lookahead_off](https://www.tradingview.com/pine-script-reference/v6/#const_barmerge.lookahead_off) always returns the last intrabar for both historical and realtime data. To prevent [repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md) (in this case, inconsistent results between realtime and historical data) use [barmerge.lookahead_off](https://www.tradingview.com/pine-script-reference/v6/#const_barmerge.lookahead_off) for lower timeframe data requests.

In most cases, using the [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) function is more suitable for lower timeframes, as it returns an [array](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) containing data from all available intrabars within a chart bar. See the section on [request.security_lower_tf()](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) to learn more.

## How can I convert the chart’s timeframe into a numeric format?

The [timeframe.in_seconds()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.in_seconds) function converts a timeframe specified in [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) format into an equivalent number of seconds. Having the timeframe in a numeric format means that scripts can calculate the number of time units within a specific timeframe, or perform operations that adjust the timeframe used in HTF calls in relation to the chart’s timeframe, as described in [this FAQ entry](by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes.md).

In this script example, we use the [timeframe.in_seconds()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.in_seconds) function to determine the chart’s timeframe, measured in seconds. Since no specific timeframe argument is specified, the function defaults to using timeframe.period, which returns the chart’s current timeframe. The script then converts the timeframe in seconds into various other units of time, including minutes, hours, and days, and displays the original string and converted numeric values in a [table](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md):
