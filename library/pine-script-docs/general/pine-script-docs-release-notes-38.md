---
title: "Release notes: October 2021 (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: October 2021 (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-37.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-39.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: October 2021 (cont. 2).

## October 2021 (cont. 2)

- [strategy.closedtrades.max_drawdown()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.max_drawdown) and [strategy.opentrades.max_drawdown()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.opentrades.max_drawdown)
- [strategy.closedtrades.exit_price()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.exit_price)
- [strategy.closedtrades.exit_bar_index()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.exit_bar_index)
- [strategy.closedtrades.exit_time()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.exit_time)
- [strategy.convert_to_account()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.convert_to_account)
- [strategy.convert_to_symbol()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.convert_to_symbol)
- [strategy.account_currency](https://www.tradingview.com/pine-script-reference/v5/#var_strategy.account_currency)

A new [earnings.standardized](https://www.tradingview.com/pine-script-reference/v5/#const_earnings.standardized) constant for the [request.earnings()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.earnings) function allows requesting standardized earnings data.

A v4 to v5 converter is now included in the Pine Script Editor. See the Pine Script v5 [Migration guide](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5.md) for more information on converting your scripts to v5.

The [Reference Manual](https://www.tradingview.com/pine-script-reference/v5/) now includes the systematic mention of the form and type (e.g., “simple int”) required for each function parameter.

The User Manual was reorganized and new content was added.

#### Changes

## October 2021 (cont. 3)

Many built-in variables, functions and function arguments were renamed or moved to new namespaces in v5. The venerable study(), for example, is now [indicator()](https://www.tradingview.com/pine-script-reference/v5/#fun_indicator), and security() is now [request.security()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.security). New namespaces now group related functions and variables together. This consolidation implements a more rational nomenclature and provides an orderly space to accommodate the many additions planned for Pine Script.

See the Pine Script v5 [Migration guide](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5.md) for a complete list of the changes made in v5.

## September 2021

New parameter has been added for the dividends(), earnings(), financial(), quandl(), security(), and splits() functions:
- ignore_invalid_symbol - determines the behavior of the function if the specified symbol is not found: if false, the script will halt and return a runtime error; if true, the function will return na and execution will continue.

## July 2021

tostring now accepts “bool” and “string” types.

New argument for time and time_close functions was added:
- timezone - timezone of the session argument, can only be used when a session is specified. Can be written out in GMT notation (e.g. “GMT-5”) or as an [IANA time zone database name](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) (e.g. “America/New_York”).

It is now possible to place a drawing object in the future with xloc = xloc.bar_index.

New argument for study and strategy functions was added:
- explicit_plot_zorder - specifies the order in which the indicator's plots, fills, and hlines are rendered. If true, the plots will be drawn based on the order in which they appear in the indicator's code, each newer plot being drawn above the previous ones.
