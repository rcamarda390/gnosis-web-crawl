---
title: "Debugging: Inspecting loops (cont. 7)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Inspecting loops (cont. 7)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-32.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-34.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Inspecting loops (cont. 7).

## Inspecting loops (cont. 7)

Note that:
- The script includes [log.warning()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.warning) calls before and after the loop to mark its start and end in the Pine Logs pane. The message marking the start of the loop also displays the current [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) value.
- The Pine Logs pane shows only the most recent 10,000 logs created on historical bars. Because this script creates multiple logs per bar, the earliest message in the pane is from less than 10,000 bars back. Programmers can use conditional logic that limits log.*() calls in order to inspect a loop’s execution flow on earlier bars with this technique. See the [Custom code filters](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section to learn more.

## Debugging collections

[Collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) are data structures that store values or references as elements, which scripts access using indices or keys, depending on the type. These structures can contain a lot of information, as the maximum number of elements across all instances of each collection type is 100,000.

Programmers can inspect a collection’s data using various techniques, depending on the types they contain and their sizes. The most common approaches include:
- Creating a “string” representation of the collection with [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) and displaying the result using [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) or other text outputs.
- Retrieving specific elements from the collection, then creating [formatted strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) for logging, or using the element values or references in other output processes.

#### Displaying collection strings

The simplest way to inspect the data of [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) and [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) of “int”, “float”, “bool”, and “string” types is to generate “string” representations with the [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) function, then display the results using [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) or other “string” outputs.
