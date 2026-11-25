---
title: "Arrays"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-2.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays.

TipThis page contains advanced material. If you’re new to Pine Script®, start by learning about core language components – such as the [type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and [the basics](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) of the [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) – and explore other, more accessible features before venturing further.

## Introduction

Pine Script arrays are one-dimensional [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that can store multiple values or references in a single location. Arrays are a more robust alternative to declaring a set of similar variables (e.g., price00, price01, price02, ...).

All elements in an array must be of the same [built-in type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [user-defined type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), or [enum type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

Similar to [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md), and other [reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), arrays and their data are accessed using references, which we often refer to as IDs. Pine Script does not use an indexing operator to access individual array elements. Instead, functions including [array.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.get) and [array.set()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.set) read and write the elements of the array associated with a specific ID.

Scripts access specific elements in an array by specifying an index in calls to these functions. The index starts at 0 and extends to one less than the number of elements in the array. Arrays in Pine Script can have dynamic sizes that vary across bars, as scripts can change the number of elements in an array on any execution. A single script can create multiple array instances. The total number of elements in any array cannot exceed 100,000.

Note

We often refer to index 0 as the beginning of an array, and the highest index value as the end of the array.

Additionally, for the sake of brevity, we sometimes use the term “array” to mean “array ID”.
