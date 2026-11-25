---
title: "Objects: Creating objects (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/objects
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Objects: Creating objects (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-objects.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-objects-3.md
---

# Objects

> Source: https://www.tradingview.com/pine-script-docs/language/objects · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Objects: Creating objects (cont. 1).

## Creating objects (cont. 1)

At this point, the foundPoint object's x field will contain the value of the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) built-in when it is created, y will contain the value of [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) and the xloc field will contain its default value of [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#const_xloc%7Bdot%7Dbar_time) because no value was defined for it when creating the object.

Object placeholders can also be created by declaring [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) object names using the following:

```
pivotPoint foundPoint = na
```

This example displays a label where high pivots are detected. The pivots are detected legsInput bars after they occur, so we must plot the label in the past for it to appear on the pivot:

```
//@version=6
indicator("Pivot labels", overlay = true)
int legsInput = input(10)

// Define the `pivotPoint` UDT.
type pivotPoint
    int x
    float y
    string xloc = xloc.bar_time

// Detect high pivots.
pivotHighPrice = ta.pivothigh(legsInput, legsInput)
if not na(pivotHighPrice)
    // A new high pivot was found; display a label where it occurred `legsInput` bars back.
    foundPoint = pivotPoint.new(time[legsInput], pivotHighPrice)
    label.new(
      foundPoint.x,
      foundPoint.y,
      str.tostring(foundPoint.y, format.mintick),
      foundPoint.xloc,
      textcolor = color.white)
```

Take note of this line from the above example:

```
foundPoint = pivotPoint.new(time[legsInput], pivotHighPrice)
```

This could also be written using the following:

```
pivotPoint foundPoint = na
foundPoint := pivotPoint.new(time[legsInput], pivotHighPrice)
```

## Creating objects (cont. 2)

When using the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword while declaring a variable assigned to an object of a [user-defined type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), the keyword automatically applies to all the object's fields:

```
//@version=6
indicator("Objects using `var` demo")

//@type A custom type to hold index, price, and volume information.
type BarInfo
    int   index = bar_index
    float price = close
    float vol   = volume

//@variable A `BarInfo` instance whose fields persist through all iterations, starting from the first bar.
var BarInfo firstBar = BarInfo.new()
//@variable A `BarInfo` instance declared on every bar.
BarInfo currentBar = BarInfo.new()

// Plot the `index` fields of both instances to compare the difference.
plot(firstBar.index)
plot(currentBar.index)
```

It's important to note that assigning an object to a variable that uses the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword does not automatically allow the object's fields to persist without rolling back on each intrabar update. One must apply the keyword to each desired field in the type declaration to achieve this behavior. For example:

```
//@version=6
indicator("Objects using `varip` fields demo")

//@type A custom type that counts the bars and ticks in the script's execution.
type Counter
    int       bars  = 0
    varip int ticks = 0

//@variable A `Counter` object whose reference persists throughout all bars.
var Counter counter = Counter.new()

// Add 1 to the `bars` and `ticks` fields. The `ticks` field is not subject to rollback on unconfirmed bars.
counter.bars  += 1
counter.ticks += 1

// Plot both fields for comparison.
plot(counter.bars, "Bar counter", color.blue, 3)
plot(counter.ticks, "Tick counter", color.purple, 3)
```

## Creating objects (cont. 3)

Note that:
- We used the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword to specify that the Counter object assigned to the counter variable persists throughout the script's execution.
- The bars field rolls back on realtime bars, whereas the ticks field does not since we included [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) in its declaration.
