---
title: "To Pine Script® version 6"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-2.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6.

## Introduction

Pine Script v6 introduces a number of changes and new features. See the [Release Notes](by-subject/pine-script-docs/general/pine-script-docs-release-notes.md) for a list of all new features.

Some changes are not compatible with v5 scripts. This guide explains how to update your script from v5 to v6. If you want to convert a script from v4 or earlier to v6, refer to the migration guides for previous versions and update the script one version at a time.

The Pine Editor converter can handle many of these changes automatically, while other changes might require manual fixes.

## Introduction (cont. 1)

Here are the changes that affect v5 scripts:
- Values of the “int” and “float” types are no longer implicitly cast to “bool”.
- Boolean values can no longer be [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), and the [na()](https://www.tradingview.com/pine-script-reference/v6/#fun_na), [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz), and [fixnan()](https://www.tradingview.com/pine-script-reference/v6/#fun_fixnan) functions no longer accept “bool” arguments.
- The [and](https://www.tradingview.com/pine-script-reference/v6/#kw_and) and [or](https://www.tradingview.com/pine-script-reference/v6/#kw_or) operators now evaluate conditions lazily.
- All request.*() functions can now execute dynamically.
- Division of two “const int” values can now return a fractional value.
- The when parameter is removed from all applicable strategy.*() functions.
- The default long and short margin percentage for strategies is now 100.
- Strategies now trim the oldest orders in their results instead of raising an error when they exceed the 9000 trade limit.
- The [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) command no longer ignores relative parameters defining take-profit and stop-loss prices or trailing stop activation levels when the call also includes arguments for the related absolute parameters.
- The history-referencing operator [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) can no longer reference the history of literal values or fields of user-defined types directly.
- Function calls can no longer include more than one argument for the same parameter.
- The offset parameter of [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) and other functions no longer accepts “series” values.
- [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values are no longer allowed in place of built-in constants of unique types.

## Introduction (cont. 2)

- The value of [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) now always includes a multiplier (e.g., "1D" instead of "D").
- Some array.*() functions now accept negative index arguments.
- Some mutable variables are no longer erroneously marked as “const”.
- The transp parameter is removed from all applicable functions.
- Some default colors and color constants have updated values.
- The [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop statement now evaluates its end boundary dynamically before every iteration.

## Converting v5 to v6 using the Pine Editor

The Pine Editor can automatically convert a v5 script to v6. The Pine Editor highlights the //@version=5 [annotation](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) of a v5 script in yellow.

To convert the script, click the editor’s “Manage script” dropdown menu and select “Convert code to v6”:

A script can be converted only if its v5 code compiles successfully. In rare cases, converting the script automatically can result in a v6 script with compilation errors. In that case, the errors are highlighted in the Editor, and you need to resolve them by using the information in the following sections.
