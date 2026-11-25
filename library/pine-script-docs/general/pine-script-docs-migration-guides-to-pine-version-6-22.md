---
title: "To Pine Script® version 6: Dynamic ​for​ loop boundaries (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: Dynamic ​for​ loop boundaries (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-21.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-23.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: Dynamic ​for​ loop boundaries (cont. 2).

## Dynamic ​for​ loop boundaries (cont. 2)

```
//@version=5
indicator("v5 vs v6 `to_num` demo")

//@variable The size of the `data` array.
int sizeInput = input.int(20, "Size", 1)

//@function Appends a new `value` to `this` array and returns the array's size.
method queue(array<float> this, float value) =>
    this.push(value)
    this.size()

//@function Removes the first value from `this` array if the size equals the `sizeInput`.
method dequeue(array<float> this) =>
    if this.size() == sizeInput
        this.shift()

//@variable An array that holds `sizeInput` recent `close` prices.
var array<float> data = array.new<float>()

//@variable The number of elements in the `data` array that are below the current bar's `ohlc4`.
int belowCount = 0

// Remove the oldest element from the `data` array when its size reaches the `sizeInput`.
data.dequeue()

// Push the bar's `close` into `data` and loop from zero to one less than the array's size.
// In v5, the loop evaluates the `data.queue()` call *once*, meaning the final counter value is fixed across iterations.
// In v6, it evaluates the call before *every* iteration, causing the array and loop boundary to expand indefinitely.
for i = 0 to data.queue(close) - 1
    // Add 1 to `belowCount` when the `data` element at index `i` is less than the `ohlc4` value.
    if data.get(i) < ohlc4
        belowCount += 1

// Plot the `belowCount` in a separate pane.
plot(belowCount, "Closes below OHLC4", color.blue, 3)
```

In v5, the above loop statement evaluates data.queue(close) - 1 only once, before it starts the first iteration. It does not execute that expression again across iterations. As such, each script execution queues exactly one new value into the data array, and the number of times the loop executes its local code does not change while the loop runs.

## Dynamic ​for​ loop boundaries (cont. 3)

However, the script does not work after conversion to v6, because the [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop evaluates data.queue(close) - 1 before every iteration. Each evaluation of the expression adds a new element to the data array and increases the to_num boundary, causing the loop to iterate indefinitely until the script raises a runtime error:

We can fix the script’s behavior by assigning the expression’s initial result to a variable outside the loop’s scope and using that variable in the [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop statement. This change prevents the expression from modifying the array’s size or altering the loop’s end boundary between iterations:
