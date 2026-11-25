---
title: "Other timeframes and data: Dynamic requests"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Dynamic requests."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-10.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Dynamic requests.

## Dynamic requests

By default, unlike all previous Pine Script versions, request.*() function calls in Pine Script v6 are dynamic.

In contrast to non-dynamic requests, dynamic requests can:
- Access data from different data feeds using a single request.*() instance with [“series” arguments](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md).
- Execute within the [local scopes](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) of [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), and [exported functions](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md).
- Execute [nested requests](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md).

Aside from the features listed above, there are insignificant differences in the behavior of dynamic and non-dynamic requests. However, for backward compatibility, programmers can deactivate dynamic requests by specifying dynamic_requests = false in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator), [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy), or [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library) declaration statement.

Note

In Pine Script v5, it is possible for scripts to call [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) or [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) containing request.*() calls inside loops or conditional structures without enabling dynamic requests. However, those wrapped requests are not truly dynamic, and they still require “simple” or weaker [qualifiers](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) for all arguments that define the requested context.

In Pine Script v6, scripts cannot use wrapped request.*() calls within the local blocks of these structures without enabling dynamic requests.

#### ​“series” arguments

## Dynamic requests (cont. 1)

Scripts without dynamic requests enabled cannot use “series” arguments for most request.*() function parameters, which means the argument values cannot change. The only exception is the expression parameter in [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security), [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf), and [request.seed()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.seed), which always allows “series” values.

In contrast, when a script allows dynamic requests, all request.*() function parameters that define parts of the ticker ID or timeframe of a request accept “series” arguments that can change with each script execution. In other words, with dynamic requests, it’s possible for a single request.*() instance to fetch data from different contexts in different executions. Some other optional parameters, such as ignore_invalid_symbol, can also accept “series” arguments, allowing additional flexibility in request.*() call behaviors.

The following script declares a symbolSeries variable that is assigned four different symbol strings in 20-bar cycles, with its value changing after every five bars. The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call uses this variable as the symbol argument. The script plots the requestedClose values, which therefore represent a different symbol’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) prices for each five-bar period.
