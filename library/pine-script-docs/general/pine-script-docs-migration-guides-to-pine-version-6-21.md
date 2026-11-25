---
title: "To Pine Script® version 6: Dynamic ​for​ loop boundaries"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: Dynamic ​for​ loop boundaries."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-20.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-22.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: Dynamic ​for​ loop boundaries.

## Dynamic ​for​ loop boundaries

A [for](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) loop is a count-controlled loop that executes successive iterations of its local block based on a counter variable. The counter starts with an initial value (from_num) and increases or decreases by a fixed amount after every iteration until it reaches the specified final value (to_num).

In Pine v5, a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop statement establishes its final counter value strictly before starting its iterations. If the script changes the value of a variable or expression used as the loop’s to_num argument during the loop’s iterations, those changes do not affect the counter’s boundaries. This behavior differs from [while](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) and [for…in](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) loops, which have control criteria that can change across iterations.

In Pine v6, all [for](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) loops dynamically evaluate their stopping criteria before each iteration. Variables and expressions used as the to_num argument that depend on values or objects modified in the loop’s scope can update the counter variable’s boundaries across iterations. This behavior enables scripts to use a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop for iterative tasks where the exact iteration boundaries are unknown before the loop starts.

Because [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop boundaries can be dynamic in Pine v6, a v5 script using this loop structure with a mutated variable or dynamic expression such as array.size(id) - 1 as the to_num argument can behave differently after conversion to v6.

## Dynamic ​for​ loop boundaries (cont. 1)

Fix: If a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop requires only one evaluation of an expression used as the to_num argument across iterations, assign the expression to a variable outside the loop’s scope, then use that variable as the to_num argument instead.

The following v5 example uses two [user-defined methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) to manage the elements in an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array). The script calls the dequeue() method before a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop to remove the first element from the data array. Then, it calls the queue() method inside the loop statement to add the current bar’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) into the array and return the array’s size for the loop’s end boundary. Within the loop’s scope, the script increments the belowCount variable by one for each element with a value below the current bar’s [ohlc4](https://www.tradingview.com/pine-script-reference/v6/#var_ohlc4) value:
