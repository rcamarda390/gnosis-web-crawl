---
title: "Strings and formatting: How can I split a string into characters?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strings-and-formatting
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings and formatting: How can I split a string into characters?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strings-and-formatting.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strings-and-formatting-4.md
---

# Strings and formatting

> Source: https://www.tradingview.com/pine-script-docs/faq/strings-and-formatting · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings and formatting: How can I split a string into characters?.

## How can I split a string into characters?

The [str.split()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.split) function splits a string into parts and stores the parts in an array. To split a string into individual characters, use an empty string "" as the separator argument. Here is a code example:

```
//@version=6
indicator("Split a string into characters")

string sourceStringInput = input.string("123456789", "String to Split")
var array<string> charactersArray = str.split(sourceStringInput, "")

if barstate.islast
    string txt = sourceStringInput + "\n" + str.tostring(charactersArray)
    var label = label.new(na, na, txt, xloc.bar_index, yloc.price, color(na), label.style_label_left, chart.fg_color, size.large, text.align_left)
    label.set_xy(label, bar_index, open)
```

[

Previous

#### Strategies](/pine-script-docs/faq/strategies)[

Next

#### Techniques](/pine-script-docs/faq/techniques)

## On this page[

- How can I place text on the chart?](#how-can-i-place-text-on-the-chart)[
- Plotting text](#plotting-text)[
- Labels](#labels)[
- Boxes](#boxes)[
- Tables](#tables)[
- How can I position text on either side of a single bar?](#how-can-i-position-text-on-either-side-of-a-single-bar)[
- How can I stack plotshape() text?](#how-can-i-stack-plotshape-text)[
- How can I print a value at the top right of the chart?](#how-can-i-print-a-value-at-the-top-right-of-the-chart)[
- How can I split a string into characters?](#how-can-i-split-a-string-into-characters)
