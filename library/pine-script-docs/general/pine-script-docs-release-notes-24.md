---
title: "Release notes: August 2023"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: August 2023."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-23.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-25.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: August 2023.

## August 2023

Added the following alert [placeholders](https://www.tradingview.com/support/solutions/43000531021):
- {{syminfo.currency}} - Returns the currency code of the current symbol (“EUR”, “USD”, etc.).
- {{syminfo.basecurrency}} - Returns the base currency code of the current symbol if the symbol refers to a currency pair. Otherwise, it returns na. For example, it returns “EUR” when the symbol is “EURUSD”.

#### Pine Script Maps

Maps are collections that hold elements in the form of key-value pairs. They associate unique keys of a fundamental type with values of a built-in or [user-defined](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) type. Unlike [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), these collections are unordered and do not utilize an internal lookup index. Instead, scripts access the values of maps by referencing the keys from the key-value pairs put into them. For more information on these new collections, see our [User Manual’s page on Maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md).

## July 2023

Fixed an issue that caused strategies to occasionally calculate the sizes of limit orders incorrectly due to improper tick rounding of the limit price.

Added a new built-in variable to the strategy.* namespace:
- [strategy.margin_liquidation_price](https://www.tradingview.com/pine-script-reference/v5/#var_strategy.margin_liquidation_price) - When a strategy uses margin, returns the price value after which a margin call will occur.

## June 2023

New syminfo.* built-in variables were added:
- [syminfo.sector](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.sector) - Returns the sector of the symbol.
- [syminfo.industry](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.industry) - Returns the industry of the symbol.
- [syminfo.country](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.country) - Returns the two-letter code of the country where the symbol is traded.

A new display parameter for all input.*() functions was added. It provides you with more control over the display of input values next to a script's name. Four arguments can be used: [display.status_line](https://www.tradingview.com/pine-script-reference/v5/#var_display.status_line), [display.data_window](https://www.tradingview.com/pine-script-reference/v5/#var_display.data_window), [display.all](https://www.tradingview.com/pine-script-reference/v5/#var_display.all), and [display.none](https://www.tradingview.com/pine-script-reference/v5/#var_display.none). Combinations of these arguments using plus or minus signs are allowed, and regardless of the argument used, input values will always continue to appear in the Inputs tab of the script’s settings.
