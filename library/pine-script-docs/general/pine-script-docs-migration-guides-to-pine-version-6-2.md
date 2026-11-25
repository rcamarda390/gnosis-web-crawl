---
title: "To Pine Script® version 6: Dynamic requests"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: Dynamic requests."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-3.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: Dynamic requests.

## Dynamic requests

In Pine v6, scripts can call all request.*() functions dynamically by default, allowing any single request.*() call instance in the code to request data from different datasets and work within local scopes.

When a script does not use [dynamic requests](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md), the context of a data request (ticker ID and timeframe) must be known on the first script execution and remain unchanged across all subsequent executions. Therefore, symbol, timeframe, and other parameters specifying a non-dynamic request.*() call’s context require arguments with the “simple” qualifier. Additionally, non-dynamic requests must execute globally, meaning they are not allowed inside the local scopes of [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) and other structures.

In contrast, when a script allows dynamic requests, it can call request.*() functions with “series” arguments for the parameters that define the context of the data requests. With this qualifier change, scripts can:
- Retrieve data from new datasets on any historical bar, even after the first available bar, with a single request.*() call instance.
- Store symbol and timeframe strings in [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md), then use the collected values to define a request.*() call’s context.
- Call request.*() functions within the local scopes of [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) and [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md).
- [Export library functions](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) containing request.*() calls.

## Dynamic requests (cont. 1)

Non-dynamic requests are the default in Pine v5. Scripts coded in v5 can execute dynamic requests, but only if programmers specify dynamic_requests = true in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator), [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy), or [library()](https://www.tradingview.com/pine-script-reference/v5/#fun_library) declaration statement. If not specified, the default argument is false.

In Pine v6, dynamic requests are always available by default. When a script includes request.*() calls, the compiler analyzes the script to determine whether dynamic requests are necessary. If unnecessary for the script, the compiler automatically turns the feature off to optimize performance.

The following v6 example uses a single [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) instance in a [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) to retrieve data for multiple symbols stored in an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array). On each iteration, the script dynamically retrieves the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) price for one of the stored symbols from the “1D” timeframe and pushes the retrieved value into an array with [array.push()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.push). After the loop terminates, the script calculates that array’s average using [array.avg()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.avg) and plots the result. In Pine v5, this script would cause a compilation error unless we included dynamic_requests = true in the declaration statement:
