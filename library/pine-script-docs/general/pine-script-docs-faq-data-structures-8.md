---
title: "Data structures: What are queues and stacks?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/data-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Data structures: What are queues and stacks?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-9.md
---

# Data structures

> Source: https://www.tradingview.com/pine-script-docs/faq/data-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Data structures: What are queues and stacks?.

## What are queues and stacks?

Scripts can use [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) to create [queues](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) and [stacks](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md).

Stacks

 A stack uses the “last in, first out” (LIFO) principle, where the most recently added item is the first to be taken away. Think of this like a stack of plates, where you can only place a new plate on top or remove the top plate. To use an array as a stack, add elements to the end of the array using [array.push()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.push) and remove elements from the end of the array using [array.pop()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.pop).

Queues

 A queue uses the “first in, first out” (FIFO) principle, where the first item to be added is the first to be removed. This kind of queue in code is like a queue in real life, such as in a coffee shop, where no matter how many people join the end of the queue, the first person still gets served first. To use an array as a queue, add elements to the end of the array using [array.push()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.push) and remove them from the beginning using [array.shift()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.shift).

Stacks are particularly useful for accessing the most recent data, such as for tracking price levels. Queues are used for sequential data processing tasks, like event handling. Two example scripts follow, to illustrate these different usages.

Example: Arrays as stacks

## What are queues and stacks? (cont. 1)

This script uses arrays as stacks to manage pivot points. It draws [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) from the pivot points and extends the lines with each new bar until price intersects them. When the script detects a pivot point, it adds (pushes) a new line to the stack. With each new bar, the script extends the end point of each line in the stack. It then checks whether price has intersected the high or low pivot lines at the top of the stack. If so, the script removes (pops) the intersected line from the stack, meaning that it will no longer be extended with new bars. Note that we do not need to iterate through the arrays to check all the lines, because price is always between only the high and low pivot lines at the end of each array.
