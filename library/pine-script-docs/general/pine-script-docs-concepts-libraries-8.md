---
title: "Libraries: Using a library"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/libraries
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Libraries: Using a library."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries-7.md
---

# Libraries

> Source: https://www.tradingview.com/pine-script-docs/concepts/libraries · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Libraries: Using a library.

## Using a library

Using a library from another script (which can be an indicator, a strategy or another library), is done through the [import](https://www.tradingview.com/pine-script-reference/v6/#kw_import) statement:

```

import <username>/<libraryName>/<libraryVersion> [as <alias>]
```

where:
- The <username>/<libraryName>/<libraryVersion> path will uniquely identify the library.
- The <libraryVersion> must be specified explicitly. To ensure the reliability of scripts using libraries, there is no way to automatically use the latest version of a library. Every time a library update is published by its author, the library's version number increases. If you intend to use the latest version of the library, the <libraryVersion> value will require updating in the [import](https://www.tradingview.com/pine-script-reference/v6/#kw_import) statement.
- The as <alias> part is optional. When used, it defines the namespace that will refer to the library's functions. For example, if you import a library using the allTime alias as we do in the example below, you will refer to that library's functions as allTime.<function_mame>(). When no alias is defined, the library's name becomes its namespace.

To use the library we published in the previous section, our next script will require an [import](https://www.tradingview.com/pine-script-reference/v6/#kw_import) statement:

```
import PineCoders/AllTimeHighLow/1 as allTime
```

As you type the user name of the library's author, you can use the Editor's ctrl + space / cmd “Auto-complete” command to display a popup providing selections that match the available libraries:

This is an indicator that reuses our library:

```
//@version=6
indicator("Using AllTimeHighLow library", "", true)
import PineCoders/AllTimeHighLow/1 as allTime

plot(allTime.hi())
plot(allTime.lo())
plot(allTime.hi(close))
```

## Using a library (cont. 1)

Note that:
- We have chosen to use the “allTime” alias for the library's instance in our script. When typing that alias in the Editor, a popup will appear to help you select the particular function you want to use from the library.
- We use the library's hi() and lo() functions without an argument, so the default [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) and [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) built-in variables will be used for their series, respectively.
- We use a second call to allTime.hi(), but this time using [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) as its argument, to plot the highest [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) in the chart's history.

[

Previous

#### Inputs](/pine-script-docs/concepts/inputs)[

Next

#### Non-standard charts data](/pine-script-docs/concepts/non-standard-charts-data)

## On this page[

- Introduction](#introduction)[
- Creating a library](#creating-a-library)[
- Library functions](#library-functions)[
- Qualified type control](#qualified-type-control)[
- User-defined types and objects](#user-defined-types-and-objects)[
- Enum types](#enum-types)[
- Publishing a library](#publishing-a-library)[
- House Rules](#house-rules)[
- Using a library](#using-a-library)
