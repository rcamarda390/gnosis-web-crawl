---
title: "Limitations: Number of calls (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/limitations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Limitations: Number of calls (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations-7.md
---

# Limitations

> Source: https://www.tradingview.com/pine-script-docs/writing/limitations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Limitations: Number of calls (cont. 1).

## Number of calls (cont. 1)

When a script executes two or more identical request.*() function calls, only the first call usually counts toward this limit. The repeated calls do not count because they reuse the data from the first call rather than executing a redundant request. Note that when a script imports [library](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) functions containing request.*() calls within their scopes, those calls do count toward this limit, even if the script already calls the same request.*() function with the same arguments in its main scope.

The script below calls [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) with the same arguments 50 times within a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop. Although the script contains more than 40 request.*() calls, it does not raise an error because each call is identical. In this case, it reuses the data from the first iteration’s [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call for the repeated calls on all subsequent iterations:

```
//@version=6
indicator("`request.*()` call limit demo")

//@variable The sum of values requested from all `request.security()` calls.
float reqSum = 0.0

// Call `request.security()` 50 times within a loop.
// More than 40 `request.*()` calls occur, but each call is identical. Redundant calls do not count toward the limit.
for i = 1 to 50
    reqSum += request.security(syminfo.tickerid, "1D", close)

plot(reqSum)
```

Here, we modified the above script to call [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) with a different timeframe argument on each iteration, meaning all 50 calls are now unique. This time, the script will reach the request.*() call limit while executing the loop and raise a runtime error because it requests a distinct dataset on each iteration:

## Number of calls (cont. 2)

```
//@version=6
indicator("`request.*()` call limit demo")

//@variable The sum of values requested from all `request.security()` calls.
float reqSum = 0.0

// Call `request.security()` 50 times within a loop with different `timeframe` arguments.
// This loop causes a runtime error when `i == 41` because each iteration executes a unique request.
for i = 1 to 50
    reqSum += request.security(syminfo.tickerid, str.tostring(i), close)

plot(reqSum)
```

Note that:
- These example scripts can call [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) within a loop and allow “series string” timeframe arguments because Pine v6 scripts enable dynamic requests by default. See [this section](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page for more information.
