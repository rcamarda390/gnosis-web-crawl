---
title: "To Pine Script® version 5"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-5
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 5."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5-2.md
---

# To Pine Script® version 5

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-5 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 5.

## Introduction

This guide documents the changes made to Pine Script from v4 to v5. It will guide you in the adaptation of existing Pine scripts to Pine Script v5. See our [Release notes](by-subject/pine-script-docs/general/pine-script-docs-release-notes.md) for a list of the new features in Pine Script v5.

The most frequent adaptations required to convert older scripts to v5 are:
- Changing [study()](https://www.tradingview.com/pine-script-reference/v4/#fun_study) for [indicator()](https://www.tradingview.com/pine-script-reference/v5/#fun_indicator) (the function’s signature has not changed).
- Renaming built-in function calls to include their new namespace (e.g., [highest()](https://www.tradingview.com/pine-script-reference/v4/#fun_highest) in v4 becomes [ta.highest()](https://www.tradingview.com/pine-script-reference/v5/#fun_ta%7Bdot%7Dhighest) in v5).
- Restructuring inputs to use the more specialized input.*() functions.
- Eliminating uses of the deprecated transp parameter by using [color.new()](https://www.tradingview.com/pine-script-reference/v5/#fun_color%7Bdot%7Dnew) to simultaneously define color and transparency for use with the color parameter.
- If you used the resolution and resolution_gaps parameters in v4’s [study()](https://www.tradingview.com/pine-script-reference/v4/#fun_study), they will require changing to timeframe and timeframe_gaps in v5’s [indicator()](https://www.tradingview.com/pine-script-reference/v5/#fun_indicator).

## v4 to v5 converter

The Pine Editor can automatically convert v4 indicators and strategies to v5. The Pine converter is described in the [Overview](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-overview.md) page.

Not all scripts can be automatically converted from v4 to v5. If you want to convert the script manually or if your indicator returns a compilation error after conversion, use the following sections to determine how to complete the conversion. A list of some errors you can encounter during the automatic conversion and how to fix them can be found in the [Common script conversion errors](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5.md) section of this guide.

## Renamed functions and variables

For clarity and consistency, many built-in functions and variables were renamed in v5. The inclusion of v4 function names in a new namespace is the cause of most changes. For example, the [sma()](https://www.tradingview.com/pine-script-reference/v4/#fun_sma) function in v4 is moved to the ta. namespace in v5: [ta.sma()](https://www.tradingview.com/pine-script-reference/v5/#fun_ta%7Bdot%7Dsma). Remembering the new namespaces is not necessary; if you type the older name of a function without its namespace in the Editor and press the ‘Auto-complete’ hotkey (Ctrl + Space, or Cmd on MacOS), a popup showing matching suggestions appears:

Not counting functions moved to new namespaces, only two functions have been renamed:
- study() is now [indicator()](https://www.tradingview.com/pine-script-reference/v5/#fun_indicator).
- tickerid() is now [ticker.new()](https://www.tradingview.com/pine-script-reference/v5/#fun_ticker%7Bdot%7Dnew).

The full list of renamed functions and variables can be found in the [All variable, function, and parameter name changes](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5.md) section of this guide.

## Renamed function parameters

The parameter names of some built-in functions were changed to improve the nomenclature. This has no bearing on most scripts, but if you used these parameter names when calling functions, they will require adaptation. For example, we have standardized all mentions:

```
// Valid in v4. Not valid in v5.
timev4 = time(resolution = "1D")
// Valid in v5.
timev5 = time(timeframe = "1D")
// Valid in v4 and v5.
timeBoth = time("1D")
```

The full list of renamed function parameters can be found in the [All variable, function, and parameter name changes](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5.md) section of this guide.
