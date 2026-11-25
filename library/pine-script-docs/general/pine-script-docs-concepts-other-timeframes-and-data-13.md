---
title: "Other timeframes and data: Dynamic requests (cont. 8)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Dynamic requests (cont. 8)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-14.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Dynamic requests (cont. 8).

## Dynamic requests (cont. 8)

Note that:
- The tuple that the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call includes as the expression argument does not depend on the htfPrices() parameters.
- The htfPrices() function includes a [runtime.error()](https://www.tradingview.com/pine-script-reference/v6/#fun_runtime.error) call that raises a custom runtime error when the timeframe argument does not represent a higher timeframe than the chart’s timeframe. See the [higher timeframes](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section for more information.
- The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call uses [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#const_barmerge.lookahead_on) and offsets each item in the tuple by one bar. This is the only recommended method to [avoid repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md).

#### Nested requests

Scripts can use dynamic requests to execute nested requests, i.e., request.*() calls that dynamically evaluate other request.*() calls that their expression arguments depend on.

## Dynamic requests (cont. 9)

When a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) or [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) call uses an empty string or [syminfo.tickerid](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.tickerid) for its symbol argument, or if it uses an empty string or [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) for the timeframe argument, the requested ticker ID or timeframe depends on the context where the call executes. This context is normally the ticker ID or timeframe of the chart that the script is running on. However, if such a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) or [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) function call is evaluated by another request.*() call, the nested request inherits that request.*() call’s ticker ID or timeframe information.

For example, the script below contains two [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) calls and uses [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) to display their results. The first call uses empty strings as its symbol and timeframe arguments, meaning that the requested context depends on where the call executes. It evaluates a concatenated string containing the call’s requested ticker ID and timeframe, and the script assigns its result to the info1 variable.

## Dynamic requests (cont. 10)

The second call requests data for a specific symbol and timeframe using the info1 variable as its expression argument. Since the info1 variable depends on the first [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call, the second call evaluates the first call within its own context. Therefore, the first call adopts the second call’s ticker ID and timeframe while executing within that context, resulting in a different returned value:

```
//@version=6
indicator("Nested requests demo")

//@variable A concatenated string containing the current `syminfo.tickerid` and `timeframe.period`.
string info1 = request.security("", "", syminfo.tickerid + "_" + timeframe.period)
//@variable A concatenated string representing the `info1` value calculated within the "NASDAQ:AAPL, 240" context.
//          This call evaluates the call on line 5 within its context to determine its result because the script
//          allows dynamic requests.
string info2 = request.security("NASDAQ:AAPL", "240", info1)

// Log the results from both calls in the Pine Logs pane on the last historical bar.
if barstate.islastconfirmedhistory
    log.info("First request: {0}", info1)
    log.info("Second request: {0}", info2)
```
