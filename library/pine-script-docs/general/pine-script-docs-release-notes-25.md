---
title: "Release notes: May 2023"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: May 2023."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-24.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-26.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: May 2023.

## May 2023

New parameter added to the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.entry), [strategy.order()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.order), [strategy.close()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.close), [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.close_all), and [strategy.exit()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.exit) functions:
- disable_alert - Disables order fill alerts for any orders placed by the function.

Our “Indicator on indicator” feature, which allows a script to pass another indicator's plot as a source value via the [input.source()](https://www.tradingview.com/pine-script-reference/v5/#fun_input.source) function, now supports multiple external inputs. Scripts can use a multitude of external inputs originating from up to 10 different indicators.

We've added the following array functions:
-

[array.every()](https://www.tradingview.com/pine-script-reference/v5/#fun_array.every) - Returns true if all elements of the id array are true, false otherwise.
-

[array.some()](https://www.tradingview.com/pine-script-reference/v5/#fun_array.some) - Returns true if at least one element of the id array is true, false otherwise. These functions also work with arrays of [int](https://www.tradingview.com/pine-script-reference/v5/#type_int) and [float](https://www.tradingview.com/pine-script-reference/v5/#type_float) types, in which case zero values are considered false, and all others true.

## April 2023

Fixed an issue with trailing stops in [strategy.exit()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.exit) being filled on high/low prices rather than on intrabar prices.

Fixed behavior of [array.mode()](https://www.tradingview.com/pine-script-reference/v5/#fun_array.mode), [matrix.mode()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.mode) and [ta.mode()](https://www.tradingview.com/pine-script-reference/v5/#fun_ta.mode). Now these functions will return the smallest value when the data has no most frequent value.

## March 2023

It is now possible to use seconds-based timeframe strings for the timeframe parameter in [request.security()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.security) and [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.security_lower_tf).

A new function was added:
- [request.currency_rate()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.currency_rate) - provides a daily rate to convert a value expressed in the from currency to another in the to currency.

## February 2023

#### Pine Script Methods

Pine Script methods are specialized functions associated with specific instances of built-in or user-defined types. They offer a more convenient syntax than standard functions, as users can access methods in the same way as object fields using the handy dot notation syntax. Pine Script includes built-in methods for [array](https://www.tradingview.com/pine-script-reference/v5/#type_array), [matrix](https://www.tradingview.com/pine-script-reference/v5/#type_matrix), [line](https://www.tradingview.com/pine-script-reference/v5/#type_line), [linefill](https://www.tradingview.com/pine-script-reference/v5/#type_linefill), [label](https://www.tradingview.com/pine-script-reference/v5/#type_label), [box](https://www.tradingview.com/pine-script-reference/v5/#type_box), and [table](https://www.tradingview.com/pine-script-reference/v5/#type_table) types and facilitates user-defined methods with the new [method](https://www.tradingview.com/pine-script-reference/v5/#kw_method) keyword. For more details on this new feature, see our [User Manual’s page on methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md).

## January 2023

New array functions were added:
- [array.first()](https://www.tradingview.com/pine-script-reference/v5/#fun_array.first) - Returns the array's first element.
- [array.last()](https://www.tradingview.com/pine-script-reference/v5/#fun_array.last) - Returns the array's last element.
