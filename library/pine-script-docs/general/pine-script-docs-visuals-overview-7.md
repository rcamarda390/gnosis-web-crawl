---
title: "Overview: Drawing visuals (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: Drawing visuals (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-8.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: Drawing visuals (cont. 1).

## Drawing visuals (cont. 1)

Scripts can create and manage drawing visuals from local scopes, so programmers can include drawing calls in [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), and [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) or [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md), unlike plot calls. While scripts can call drawing functions globally, it’s rarely necessary to execute drawings on every bar. Further, because scripts that create drawing objects on each bar are likely to reach the [limit](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) for that drawing type, it’s more usual to create drawings in local scopes.

The ability of drawing functions to display dynamic data at any available chart location and to run in local scopes makes them useful debugging tools. See the [Pine drawings](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section of the [Debugging](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) page for more information.

## Display and customization

Unlike plots, drawings do not [display in other locations](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md) – they display a visual only in the chart pane. Therefore, they cannot show any numeric results in the script’s status line, price scale, or Data Window, or by hovering over the drawing. Likewise, using drawings in a script does not automatically generate color/style customization options in the indicator’s “Style” tab.

Instead, the “Style” settings generate a checkbox for each drawing type used by a script, which toggles the visibility of all objects of that type in that indicator:

However, since drawings accept “series” arguments, scripts can use [inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) to create fully customizable drawing visuals. For example, this script uses [string inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md), [color inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md), and [integer inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) to allow users to easily customize the appearance of the [table](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) and [label](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) visuals from the indicator’s “Inputs” tab:
