---
title: "Loops: Looping through arrays (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: Looping through arrays (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-19.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: Looping through arrays (cont. 4).

## Looping through arrays (cont. 4)

Note that:
- This example adds 1 to the index in the [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) call to start the numerated list with a value of "1", because [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) indices always begins at 0.
- On the third loop iteration, when index == 2, the script adds an "-- ELEMENT SKIPPED --" message to the labelText instead of the retrieved element and uses the continue keyword to skip the remainder of the iteration. See [this section](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) above to learn more about loop keywords.

Let’s explore an advanced example demonstrating the utility of [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loops. The following indicator draws a fixed number of horizontal [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) at pivot high values calculated from a [ta.pivothigh()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.pivothigh) call, and it analyzes the lines within a loop to determine which ones represent active (uncrossed) pivots.

## Looping through arrays (cont. 5)

Each time the script detects a new pivot high point, it creates a new [line](https://www.tradingview.com/pine-script-reference/v6/#type_line), inserts that line at the beginning of the pivotLines array, then removes the oldest element and deletes its ID using [line.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.delete). The script accesses each [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) within the [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) using a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop, analyzing and [modifying](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) the properties of the line referenced on each iteration. When the current [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) crosses above the pivotLine, the script changes its style to signify that it is no longer an active level. Otherwise, it extends the line’s x2 coordinate and uses its price to calculate the average active pivot value. The script also plots each pivot high value and the average active pivot value on the chart:
