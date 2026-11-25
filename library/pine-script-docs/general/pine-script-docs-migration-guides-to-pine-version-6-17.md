---
title: "To Pine Script® version 6: Lazy evaluation of conditions (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: Lazy evaluation of conditions (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-16.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-18.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: Lazy evaluation of conditions (cont. 1).

## Lazy evaluation of conditions (cont. 1)

If we convert the script above to v6, we see that the plotted signals differ between the two scripts. This variation occurs because of the lazy bool evaluation – since an and condition is only true if all its arguments are true, when close > open is false, the and condition is definitely false regardless of the second argument ta.rsi(close, 14) > 50. Consequently, the [ta.rsi()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.rsi) call is not evaluated on every bar, which interferes with the internal history that the RSI function stores for its calculation and results in incorrect values:

Fix: Ensure that the script evaluates all functions that rely on previous values on each bar. For example, extract calls that rely on historical context to the global scope and assign them to a variable. Then, reference that variable in the and and or conditions.

Note that you can and should take advantage of the lazy bool evaluation to create smarter, more concise code.

For example, the script below calls [array.first()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.first) on an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) that is occasionally empty (on bars where close > open is false). In Pine v5, calling [array.first()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.first) on an empty array results in a runtime error, so you must keep the two [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if)-conditions that check the array size and first element separated in different scopes to avoid the error. However, in Pine v6, you can have the two conditions in the same scope without error because the and condition’s lazy evaluation ensures that [array.first()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.first) will only be called if array.size() != 0 is true first:

## Lazy evaluation of conditions (cont. 2)

```
//@version=5
indicator("Lazy evaluation error showcase")

array<bool> myArray = array.new<bool>()

if close > open
    myArray.push(true)

// Causes a runtime error in v5 when trying to call `array.first()` on an empty array.
// Works in v6 because `array.first()` is only called if the array is not empty.
if myArray.size() != 0 and myArray.first()
    label.new(bar_index, high, "Test")

// A correct approach for v5: `array.first()` is only called when we're sure the array is not empty.
if myArray.size() != 0
    if myArray.first()
        label.new(bar_index, high, "Test")
```

## Cannot repeat parameters

In v5, you can specify the same parameter in a function more than once. However, doing so raises a compiler warning, and only the first value will be used.

```
// In v5, compiles but raises warning. Only uses first value, so plot color will be `blue`.
plot(close, "Close", color = color.blue, linewidth = 2, color = color.red)
```

In v6, you can specify a parameter only once, and doing otherwise will result in a compilation error.

Fix: Remove the duplicate parameters.

```
// In v6, script will not compile if parameter is specified more than once.
plot(close, "Close", color = color.blue, linewidth = 2)
```
