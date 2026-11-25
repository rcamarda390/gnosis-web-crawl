---
title: "pine-script-docs errors--RE10139"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/RE10139
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--RE10139."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139-2.md
---

# pine-script-docs errors--RE10139

> Source: https://www.tradingview.com/pine-script-docs/errors/RE10139 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--RE10139.

[User Manual](https://www.tradingview.com/pine-script-docs)/[Errors and warnings](by-subject/pine-script-docs/general/pine-script-docs-errors-overview.md)/RE10139

## Memory limits exceeded

The most common cause of this error is the retrieval of custom [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) and [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) from request.*() functions such as [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security). Other possible causes include unnecessary drawing updates, excess historical buffer capacity, or inefficient use of [max_bars_back()](https://www.tradingview.com/pine-script-reference/v6/#fun_max_bars_back).

The sections below explain these issues and potential solutions to fix them.

## Requesting collections and other objects with ​request.*()​ calls

The “Memory limits exceeded” error most often occurs when a script calls [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) or other request.*() functions to create custom [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) or [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) on the dataset for another symbol or timeframe.

When a script executes a data request, the retrieved data is copied and stored in memory on each bar, enabling the script to reference that data on subsequent bars as it executes across the main dataset. Storing requested results for each bar can consume a lot of memory, depending on the type of data. Requesting the references (IDs) of large collections on each bar can easily lead to excessive memory consumption.

For example, the script below calls [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to request the result of a [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) call evaluated on the “1D” timeframe. The custom function (dataFunction()) creates a “float” [array](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) and assigns its ID to a persistent variable declared [using the var keyword](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md). On each bar, the function pushes a new [balance of power (BOP)](https://www.tradingview.com/support/solutions/43000589100-balance-of-power-bop/) value into its array and returns the array’s ID. Each time that the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call evaluates the dataFunction() call, it creates a new copy of the array and returns that copy’s ID. Storing a new copy of the array on each bar requires a lot of memory. Consequently, this script can exceed the memory limits when it runs on datasets that have a lengthy history:
