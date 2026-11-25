---
title: "Text and shapes: Creating and modifying labels (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Text and shapes: Creating and modifying labels (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-9.md
---

# Text and shapes

> Source: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Text and shapes: Creating and modifying labels (cont. 2).

## Creating and modifying labels (cont. 2)

where:
- id is the ID of the label whose property is to be modified.
- The next parameter is the property of the label to modify. It depends on the setter function used. [label.set_xy()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_xy) changes two properties, so it has two such parameters.

This is how you can create labels in their simplest form:

```
//@version=6
indicator("", "", true)
label.new(bar_index, high)
```

Note that:
- The label is created with the parameters x = bar_index (the index of the current bar, [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index)) and y = high (the bar's [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) value).
- We do not supply an argument for the function's text parameter. Its default value being an empty string, no text is displayed.
- No logic controls our [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) call, so labels are created on every bar.
- Only the last 54 labels are displayed because our [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) call does not use the max_labels_count parameter to specify a value other than the ~50 default.
- Labels persist on bars until your script deletes them using [label.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.delete), or garbage collection removes them.

In the next example we display a label on the bar with the highest [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) value in the last 50 bars:

## Creating and modifying labels (cont. 3)

```
//@version=6
indicator("", "", true)

// Find the highest `high` in last 50 bars and its offset. Change it's sign so it is positive.
LOOKBACK = 50
hi = ta.highest(LOOKBACK)
highestBarOffset = - ta.highestbars(LOOKBACK)

// Create label on bar zero only.
var lbl = label.new(na, na, "", color = color.orange, style = label.style_label_lower_left)
// When a new high is found, move the label there and update its text and tooltip.
if ta.change(hi) != 0
    // Build label and tooltip strings.
    labelText = "High: " + str.tostring(hi, format.mintick)
    tooltipText = "Offest in bars: " + str.tostring(highestBarOffset) + "\nLow: " + str.tostring(low[highestBarOffset], format.mintick)
    // Update the label's position, text and tooltip.
    label.set_xy(lbl, bar_index[highestBarOffset], hi)
    label.set_text(lbl, labelText)
    label.set_tooltip(lbl, tooltipText)
```

Note that:
- We create the label on the first bar only by using the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword to declare the lbl variable that contains the label's ID. The x, y and text arguments in that [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) call are irrelevant, as the label will be updated on further bars. We do, however, take care to use the color and style we want for the labels, so they don't need updating later.
- On every bar, we detect if a new high was found by testing for changes in the value of hi
- When a change in the high value occurs, we update our label with new information. To do this, we use three label.set*() calls to change the label's relevant information. We refer to our label using the lbl variable, which contains our label's ID. The script is thus maintaining the same label throughout all bars, but moving it and updating its information when a new high is detected.

Here we create a label on each bar, but we set its properties conditionally, depending on the bar's polarity:

## Creating and modifying labels (cont. 4)

```
//@version=6
indicator("", "", true)
lbl = label.new(bar_index, na)
if close >= open
    label.set_text( lbl, "green")
    label.set_color(lbl, color.green)
    label.set_yloc( lbl, yloc.belowbar)
    label.set_style(lbl, label.style_label_up)
else
    label.set_text( lbl, "red")
    label.set_color(lbl, color.red)
    label.set_yloc( lbl, yloc.abovebar)
    label.set_style(lbl, label.style_label_down)
```
