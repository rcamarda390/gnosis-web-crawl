---
title: "To Pine Script® version 6: Negative indices in arrays"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: Negative indices in arrays."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-20.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: Negative indices in arrays.

## Negative indices in arrays

Some array functions now accept negative indices.

In v5, array functions that require an element’s index always expect a value greater than or equal to 0. Therefore, functions like [array.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.get), [array.insert()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.insert), [array.set()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.set), and [array.remove()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.remove) raise a runtime error if a negative index is passed.

In v6, [array.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.get), [array.insert()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.insert), [array.set()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.set), and [array.remove()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.remove) allow you to pass a negative index to request items from the end of the array. For example, -1 refers to the last item in the array, -2 refers to the second to last, and so forth.

```
//@variable Array of "int" numbers from 1 to 5.
array<int> countingArray = array.from(1, 2, 3, 4, 5)
// Array indexing starts from 0 to retrieve first element in both v5 and v6.
int firstValue = countingArray.get(0)       //Returns "1"

// In v6, can retrieve last array element using negative index. This index is invalid in v5.
int lastValue = countingArray.get(-1)       //Returns "5"

// Other `array.*()` functions also accept negative indexing in v6. These lines raise runtime errors in v5.
countingArray.set(-2, 10)                   // Updated array: [1, 2, 3, 10, 5]
countingArray.remove(-5)                    // Updated array: [2, 3, 10, 5]
countingArray.insert(-1, 20)                // Updated array: [2, 3, 10, 20, 5]
```

As a result, scripts that return a runtime error for using negative indices in v5 can be executed without error in v6.

## Negative indices in arrays (cont. 1)

However, if you create or update a script in v6, you must be aware of this new behavior to ensure that the script does not behave unexpectedly.

Keep in mind that negative indexing is still bound by the size of the array. Therefore, an array of 5 elements only accepts indexing from 0 to 4 (first to last element) or -1 to -5 (last to first element). Any other indices are out of bounds and raise a runtime error:

```
//@variable Array of "int" numbers from 1 to 5.
array<int> countingArray = array.from(1, 2, 3, 4, 5)

// Trying to index negatively beyond the size of the array causes a runtime error.
countingArray.remove(-6)
```
