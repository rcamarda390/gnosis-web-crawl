---
title: "To Pine Script® version 6: Dynamic ​for​ loop boundaries (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: Dynamic ​for​ loop boundaries (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-22.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: Dynamic ​for​ loop boundaries (cont. 4).

## Dynamic ​for​ loop boundaries (cont. 4)

```
//@version=6
indicator("v5 to v6 fixed `to_num` demo")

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

// Push the `close` into the `data` array and assign one less than the array's size to a variable,
// ensuring only one evaluation per script execution.
int lastCount = data.queue(close) - 1

// Use `lastCount` as the `to_num` in the `for` loop statement.
// This change prevents the array and loop from expanding indefinitely,
// because the value is calculated *outside* the loop's scope.
for i = 0 to lastCount
    // Add 1 to `belowCount` when the `data` element at index `i` is less than the `ohlc4` value.
    if data.get(i) < ohlc4
        belowCount += 1

// Plot the `belowCount` in a separate pane.
plot(belowCount, "Closes below OHLC4", color.blue, 3)
```

[

Previous

#### Overview](/pine-script-docs/migration-guides/overview)[

Next

#### To Pine Script® version 5](/pine-script-docs/migration-guides/to-pine-version-5)

## On this page[

- Introduction](#introduction)[
- Converting v5 to v6 using the Pine Editor](#converting-v5-to-v6-using-the-pine-editor)[
- Dynamic requests](#dynamic-requests)[
- Types](#types)[
- Explicit “bool” casting](#explicit-bool-casting)[
- Boolean values cannot be na](#boolean-values-cannot-be-na)[
- Unique parameters cannot be na](#unique-parameters-cannot-be-na)[
- Constants](#constants)[
- Fractional division of constants](#fractional-division-of-constants)[
- Mutable variables are always “series”](#mutable-variables-are-always-series)[
- Color changes](#color-changes)[
- Strategies](#strategies)[
- Removal of when parameter](#removal-of-when-parameter)[
- Default margin percentage](#default-margin-percentage)[
- Excess orders are trimmed](#excess-orders-are-trimmed)[
- strategy.exit() evaluates parameter pairs](#strategyexit-evaluates-parameter-pairs)[
- History-referencing operator](#history-referencing-operator)[
- No history for literal values](#no-history-for-literal-values)[
- History of UDT fields](#history-of-udt-fields)[
- Timeframes must include a multiplier](#timeframes-must-include-a-multiplier)[
- Lazy evaluation of conditions](#lazy-evaluation-of-conditions)[
- Cannot repeat parameters](#cannot-repeat-parameters)[
- No series offset values](#no-series-offset-values)[
- Minimum linewidth is 1](#minimum-linewidth-is-1)[
- Negative indices in arrays](#negative-indices-in-arrays)[
- The transp parameter is removed](#the-transp-parameter-is-removed)[
- Dynamic for loop boundaries](#dynamic-for-loop-boundaries)
