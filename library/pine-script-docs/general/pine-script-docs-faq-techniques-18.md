---
title: "Techniques: How can I organize my script’s inputs in the Settings/Inputs tab? (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/techniques
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Techniques: How can I organize my script’s inputs in the Settings/Inputs tab? (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-19.md
---

# Techniques

> Source: https://www.tradingview.com/pine-script-docs/faq/techniques · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Techniques: How can I organize my script’s inputs in the Settings/Inputs tab? (cont. 3).

## How can I organize my script’s inputs in the Settings/Inputs tab? (cont. 3)

Tips:
- Order the inputs to prioritize user convenience rather than to reflect the order used in the script’s calculations.
- Never use two checkboxes for mutually exclusive selections. Use dropdown menus instead.
- Remember that dropdown menus can accommodate long strings.
- Provide adequate minimum and maximum values for numeric values, selecting the proper [float](https://www.tradingview.com/pine-script-reference/v6/#type_float) or [int](https://www.tradingview.com/pine-script-reference/v6/#type_int) type.
- Customize step values based on the specific needs of each input.
- Because checkboxes cannot be indented, use the [input()](https://www.tradingview.com/pine-script-reference/v6/#fun_input) function’s options parameter to create dropdown selections so that the sections appear more organized compared to using checkboxes.
- Observe how the level3Input is calculated as a boolean variable by comparing the input with the EQ1 “ON’’ constant. This method provides a visually appealing indented on-off switch in the menu without adding complexity to the code.
- For a consistent visual appearance, vertically center the separator titles across all inputs. Due to the proportional spacing of the font, achieving this might require some trial and error.
- To ensure that separators align just slightly to the left of the furthest edge of dropdowns, begin with the longest input title, because it sets the width of the window.
- To avoid adjusting separators if the longest input title is shorter than initially anticipated, extend its length using Unicode white space. Refer to the code example for input level4Input for a demonstration.

## Can I plot values from a local scope?

A script can use plot*() functions and other [plot visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md) only in the [global scope](by-subject/pine-script-docs/general/pine-script-docs-faq-programming.md) – they cannot be included in the local scopes of [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), or [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) and [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md). Therefore, plots can only use variables and literals that are declared globally.

However, programmers can [extract data from local scopes](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) to the global scope to make the data accessible to plot*() functions. Assign the local scope values to globally declared variables, using [return expressions](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) or [reference types](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md), then use these global variables in plot*() calls to visualize the local data.

Alternatively, use [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) or [drawings](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) to display values from within local scopes directly.

[

Previous

#### Strings and formatting](/pine-script-docs/faq/strings-and-formatting)[

Next

#### Times, dates, and sessions](/pine-script-docs/faq/times-dates-and-sessions)
