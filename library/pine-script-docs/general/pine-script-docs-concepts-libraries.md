---
title: "Libraries"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/libraries
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Libraries."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries-2.md
---

# Libraries

> Source: https://www.tradingview.com/pine-script-docs/concepts/libraries · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Libraries.

## Introduction

Pine Script® libraries are publications containing functions that can be reused in indicators, strategies, or in other libraries. They are useful to define frequently-used functions so their source code does not have to be included in every script where they are needed.

A library must be published (privately or publicly) before it can be used in another script. All libraries are published open-source. Public scripts can only use public libraries and they must be open-source. Private scripts or personal scripts saved in the Pine Script Editor can use public or private libraries. A library can use other libraries, or even previous versions of itself.

Library programmers should be familiar with Pine’s typing nomenclature, scopes, and user-defined functions. For more information, see the User Manual’s pages on the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and [User-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md).

You can browse public library scripts in the [Community Scripts](https://www.tradingview.com/scripts/?script_type=libraries) feed.

## Creating a library

A library is a special kind of script that begins with the [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library) declaration statement, rather than [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy). A library contains exportable [function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md), [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md), [UDT](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and [enum](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) definitions, which constitute the only visible part of the library when imported by another script. Like other script types, libraries can also include Pine Script code in their global scopes. Programmers typically use a library's global code to demonstrate how other scripts can use its exported structures.

A library script has a structure like the following, which must include one or more exportable functions or types:

```
//@version=6

// @description <library_description>
library(title, overlay)

<script_code>

//@type <type_description>
//@field <field_name> <field_description>
// ...
export type <UDT_identifier>
    <field_type> <field_name>[ = <value>]
    ...

//@enum <enum_description>
//@field <field_name> <field_description>
// ...
export enum <enum_name>
    <field_name>[ = <field_title>]
    ...

//@function <function_description>
//@param <parameter> <parameter_description>
//@returns <return_value_description>
export <function_name>([simple/series] <parameter_type> <parameter_name> [= <default_value>] [, ...]) =>
    <function_code>

<script_code>
```
