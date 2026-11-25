---
title: "Text and shapes: Deleting labels (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Text and shapes: Deleting labels (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-12.md
---

# Text and shapes

> Source: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Text and shapes: Deleting labels (cont. 1).

## Deleting labels (cont. 1)

Note that:
- We define a MAX_LABELS constant to hold the maximum quantity of labels a script can accommodate. We use that value to set the max_labels_count parameter's value in our [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) call, and also as the maxval value in our [input.int()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.int) call to cap the user value.
- We create a new label when our RSI breaches its highest value of the last 20 bars. Note the offset of [1] we use in if myRSI > ta.highest(myRSI, 20)[1]. This is necessary. Without it, the value returned by [ta.highest()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.highest) would always include the current value of myRSI, so myRSI would never be higher than the function's return value.
- After that, we delete the oldest label in the [label.all](https://www.tradingview.com/pine-script-reference/v6/#var_label.all) array that is automatically maintained by the Pine Script runtime and contains the ID of all the visible labels drawn by our script. We use the [array.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.get) function to retrieve the array element at index zero (the oldest visible label ID). We then use [label.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.delete) to delete the label linked with that ID.

Note that if one wants to position a label on the last bar only, it is unnecessary and inefficent to create and delete the label as the script executes on all bars, so that only the last label remains:

```
// INEFFICENT!
//@version=6
indicator("", "", true)
lbl = label.new(bar_index, high, str.tostring(high, format.mintick))
label.delete(lbl[1])
```

This is the efficient way to realize the same task:

## Deleting labels (cont. 2)

```
//@version=6
indicator("", "", true)
if barstate.islast
    // Create the label once, the first time the block executes on the last bar.
    var lbl = label.new(na, na)
    // On all iterations of the script on the last bar, update the label's information.
    label.set_xy(lbl, bar_index, high)
    label.set_text(lbl, str.tostring(high, format.mintick))
```

## Realtime behavior

Labels are subject to both commit and rollback actions, which affect the behavior of a script when it executes on the realtime bar. See the [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) page to learn more.

This script demonstrates the effect of rollback when running on the realtime bar:

```
//@version=6
indicator("", "", true)
label.new(bar_index, high)
```

On realtime bars, [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) creates a new label on every script update, but because of the rollback process, the label created on the previous update on the same bar is deleted. Only the last label created before the realtime bar's close will be committed, and thus persist.
