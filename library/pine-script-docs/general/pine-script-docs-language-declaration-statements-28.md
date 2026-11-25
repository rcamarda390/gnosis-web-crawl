---
title: "Declaration statements: ​dynamic_requests​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​dynamic_requests​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-27.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-29.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​dynamic_requests​.

## ​dynamic_requests​

The dynamic_requests parameter of the [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library) declaration statement specifies whether the library can use [dynamic requests](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md). If the argument is true (default), the library can use request.*() function calls with [“series” arguments](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) to define the requested ticker ID and timeframe, include request.*() calls [in the local scopes](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) of [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) or [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), and execute [nested requests](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md). Additionally, the library can export [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) and [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) that use request.*() calls within their [function scopes](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md).

NoteAll request.*() calls in a library’s exported functions cannot use expression arguments that depend on any of the functions’ parameters. However, request.*() call arguments that define ticker ID, timeframe, and other settings of a request can depend on exported function parameters.

If the dynamic_requests argument is false, the library allows request.*() calls only in the global scope or within non-exported functions, and those calls require arguments with “simple” or a weaker [type qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) for all parameters except for expression.

## ​dynamic_requests​ (cont. 1)

The example library below exports a custom requestFinancialInsights() function, which uses multiple request.*() calls to retrieve the quarterly Earnings Per Share (EPS), total revenue, total outstanding shares for a stock, and estimates the instrument’s market capitalization. The function returns a [tuple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) containing all four values. The library can export this function because its declaration statement enables dynamic requests.

The library’s example code, listed below the user-defined function, demonstrates one way that programmers who import the library can use the function. The code creates a table and populates its cells with a requestFinancialInsights() call’s results on the last available bar:
