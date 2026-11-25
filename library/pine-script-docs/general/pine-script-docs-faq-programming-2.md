---
title: "Programming: Is Pine Script an object-oriented language?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/programming
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Programming: Is Pine Script an object-oriented language?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-programming.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-programming-3.md
---

# Programming

> Source: https://www.tradingview.com/pine-script-docs/faq/programming · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Programming: Is Pine Script an object-oriented language?.

## Is Pine Script an object-oriented language?

Although Pine Script is not strictly an object-oriented programming language, it incorporates some object-oriented features, notably [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) (UDTs). Scripts can create [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) as instances of a UDT. These objects have one or more fields, which can store values of various data types.

Here is a simple example of how to use the [type](https://www.tradingview.com/pine-script-reference/v6/#kw_type) keyword to create an object:

```
//@version=6
indicator("Object demo")

// Define a new type named `pivot`.
type pivot
    int   x
    float y
    bool  isHigh

// Create a new `pivot` with specific values.
pivot newPivot = pivot.new(bar_index, close, true)

// Plot the `y` component of `newPivot`.
plot(newPivot.y)
```

In this example, we create an object newPivot, which is an instance of the user-defined type pivot. The script then plots the y field of newPivot.

## How can I access the source code of built-in indicators?

There are two ways to access the source code of built-in indicators that are written in Pine:

Create a new indicator

In the Pine Script Editor, click the dropdown menu (the arrow in the upper-left corner of the editor pane) and choose the “Create new” > “Built in…” option. Select the built-in indicator that you want to work with.

Edit the code

 With the indicator displayed on the chart, click on the curly braces {} next to the indicator name to open it in the Pine Editor. To edit the code, click the option to create a working copy.

Some built-in indicators, such as the Volume Profile or chart pattern indicators, are not written in Pine and so the code for these indicators is not accessible. These indicators are not included in the “Built-in script” menu, and curly braces are not displayed next to their names on the chart.

## How can I examine the value of a string in my script?

Scripts can print [strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) to Pine Logs on any or every bar, along with messages about the logic of the script at that point. See the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section of the User Manual for information about logging.

Scripts can also display string in [labels](https://www.tradingview.com/pine-script-docs/concepts/text-and-shapes/#labels) or label tooltips. The following example script displays a string in a label on the last bar of the chart using a custom function.

```
//@version=6
indicator("print()", "", true)

print(string txt) =>
    // Create a persistent label
    var label myLabel = label.new(bar_index, na, txt, xloc.bar_index, yloc.price, color(na), label.style_label_left, chart.fg_color, size.large, text.align_left)
    // Update the label's x and y position, and the text it displays.
    label.set_xy(myLabel, bar_index, open)
    label.set_text(myLabel, txt)

if barstate.islast
    print("Timeframe = " + timeframe.period)
```

## How can I visualize my script’s conditions?

If a script contains complex logical conditions, it can be difficult to debug the output. Visualizing each condition separately can help to debug any problems. See the [Plotting and coloring conditions](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section of the User Manual for an example.

## How can I make the console appear in the editor?

To display the console in the editor, either press the keyboard shortcut Ctrl + ` (grave accent), or right-click within the editor and choose the “Toggle Console” option.
