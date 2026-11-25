---
title: "Strings and formatting: How can I position text on either side of a single bar?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strings-and-formatting
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings and formatting: How can I position text on either side of a single bar?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strings-and-formatting.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strings-and-formatting-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strings-and-formatting-5.md
---

# Strings and formatting

> Source: https://www.tradingview.com/pine-script-docs/faq/strings-and-formatting · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings and formatting: How can I position text on either side of a single bar?.

## How can I position text on either side of a single bar?

Scripts can position a label to the right of a bar by using style = label.style_label_left. This style points the label to the right and places it to the left. Likewise, a label with style = label.style_label_right displays to the right of the bar, pointing left.

To manage the alignment of the text within the label, use the textalign parameter.

The following example script draws three labels on the chart’s last bar, with different style and textalign values. User inputs control whether individual labels appear, and the central label is off by default for readability. If the input to hide the background is enabled, the color is set to [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) so that it does not appear. Note that the proper way to do this is to cast it to a color by using color(na).

## How can I position text on either side of a single bar? (cont. 1)

```
//@version=6
indicator("Text position demo", "", true)

hideBackgroundInput = input.bool(false, "Hide Background")
color backgroundColor = hideBackgroundInput ? color(na) : color.new(color.gray,70)
// @function            Prints a label with the specified text at a specific position and alignment.
// @param txt           (string) The text to be displayed in the label.
// @param pos           (string) The label style.
// @param align         (string) The horizontal alignment of text within the label.
// @returns             (void) Function has no explicit return.
print(string txt, string pos, string align) =>
    var label lbl = label.new(na, na, na, xloc.bar_index, yloc.price, backgroundColor, pos, chart.fg_color,
      size.huge, align, text_font_family = font.family_monospace)
    label.set_xy(lbl, bar_index, high)
    label.set_text(lbl, txt)

if input.bool(true, "Show Left Label")
    print("label_left\ntext.align_left", label.style_label_left,   text.align_left)
if input.bool(true, "Show Right Label")
    print("label_right\ntext.align_right", label.style_label_right,  text.align_right)
if input.bool(false, "Show Center Label")
    print("label_center\nalign_center",  label.style_label_center, text.align_center)
```

## How can I stack plotshape() text?

To make multiple text plots visible on the same bar, the text on one plot must be raised or lowered so that it does not overlap with another plot.

To add a blank line in a [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) or [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) call, add the newline character \n. Text above the bar or at the top of the chart can only be raised, by adding a newline after the text. Newlines added before the text are ignored. Likewise, text below the bar or at the bottom of the chart can only be lowered, by adding a newline before the text.

The following example script shows how to correctly stack text by inserting a blank line over or under other text:

```
//@version=6
indicator("Stack text demo", "", true)

plotshape(true, "", shape.arrowup,   location.abovebar, color.green,  textcolor = color.green,  text = "A")
plotshape(true, "", shape.arrowup,   location.abovebar, color.lime,   textcolor = color.lime,   text = "B\n")
plotshape(true, "", shape.arrowdown, location.belowbar, color.red,    textcolor = color.red,    text = "C")
plotshape(true, "", shape.arrowdown, location.belowbar, color.maroon, textcolor = color.maroon, text = "\nD")
```

## How can I print a value at the top right of the chart?

Refer to the [Placing a single value in a fixed position](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) section of the [Tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) page. The example in that section uses a single-cell table to display a string representation of a value in the top-right corner of the chart.
