---
title: "Text and shapes: Positioning labels (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Text and shapes: Positioning labels (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-11.md
---

# Text and shapes

> Source: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Text and shapes: Positioning labels (cont. 2).

## Positioning labels (cont. 2)

|  Argument |  Label |  Label with text |  Argument |  Label |  Label with text |
|  label.style_xcross |   |   |  label.style_label_up |   |   |
|  label.style_cross |   |   |  label.style_label_down |   |   |
|  label.style_flag |   |   |  label.style_label_left |   |   |
|  label.style_circle |   |   |  label.style_label_right |   |   |
|  label.style_square |   |   |  label.style_label_lower_left |   |   |
|  label.style_diamond |   |   |  label.style_label_lower_right |   |   |
|  label.style_triangleup |   |   |  label.style_label_upper_left |   |   |
|  label.style_triangledown |   |   |  label.style_label_upper_right |   |   |
|  label.style_arrowup |   |   |  label.style_label_center |   |   |
|  label.style_arrowdown |   |   |  label.style_none |   |   |

When using [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#const_xloc.bar_time), the x value must be a UNIX timestamp in milliseconds. See the page on [Time](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) for more information. The start time of the current bar can be obtained from the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) built-in variable. The bar time of previous bars is time[1], time[2] and so on. Time can also be set to an absolute value with the [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) function. You may add or subtract periods of time to achieve relative time offset.

Let's position a label one day ago from the date on the last bar:

```
//@version=6
indicator("")
daysAgoInput = input.int(1, tooltip = "Use negative values to offset in the future")
if barstate.islast
    MS_IN_ONE_DAY = 24 * 60 * 60 * 1000
    oneDayAgo = time - (daysAgoInput * MS_IN_ONE_DAY)
    label.new(oneDayAgo, high, xloc = xloc.bar_time, style = label.style_label_right)
```

## Positioning labels (cont. 3)

Note that because of varying time gaps and missing bars when markets are closed, the positioning of the label may not always be exact. Time offsets of the sort tend to be more reliable on 24x7 markets.

You can also offset using a bar index for the x value, e.g.:

```
label.new(bar_index + 10, high)
label.new(bar_index - 10, high[10])
label.new(bar_index[10], high[10])
```

## Reading label properties

The following getter functions are available for labels:
- [label.get_x()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.get_x)
- [label.get_y()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.get_y)
- [label.get_text()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.get_text)

They all have a similar signature. The one for [label.get_text()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.get_text) is:

```

label.get_text(id) → series string
```

where id is the label whose text is to be retrieved.

## Cloning labels

The [label.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.copy) function is used to clone labels. Its syntax is:

```

label.copy(id) → void
```

## Deleting labels

The [label.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.delete) function is used to delete labels. Its syntax is:

```

label.delete(id) → void
```

To keep only a user-defined quantity of labels on the chart, one could use code like this:

```
//@version=6
MAX_LABELS = 500
indicator("", max_labels_count = MAX_LABELS)
qtyLabelsInput = input.int(5, "Labels to keep", minval = 0, maxval = MAX_LABELS)
myRSI = ta.rsi(close, 20)
if myRSI > ta.highest(myRSI, 20)[1]
    label.new(bar_index, myRSI, str.tostring(myRSI, "#.00"), style = label.style_none)
    if array.size(label.all) > qtyLabelsInput
        label.delete(array.get(label.all, 0))
plot(myRSI)
```
