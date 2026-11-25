---
title: "Text and shapes: Text formatting"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Text and shapes: Text formatting."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-13.md
---

# Text and shapes

> Source: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Text and shapes: Text formatting.

## Text formatting

Drawing objects like [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md), [tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md), and [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) have text-related properties that allow users to customize how an object’s text appears on the chart. Some common properties include the text color, size, font family, and typographic emphasis.

Programmers can set an object’s text properties when initializing it using the [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new), [box.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.new), or [table.cell()](https://www.tradingview.com/pine-script-reference/v6/#fun_table.cell) parameters. Alternatively, they can use the corresponding setter functions, e.g., [label.set_text_font_family()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_text_font_family), [table.cell_set_text_color()](https://www.tradingview.com/pine-script-reference/v6/#fun_table.cell_set_text_color), [box.set_text_halign()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_text_halign), etc.

All three drawing objects have a text_formatting parameter, which sets the typographic emphasis to display bold, italicized, or unformatted text. It accepts the constants [text.format_bold](https://www.tradingview.com/pine-script-reference/v6/#const_text.format_bold), [text.format_italic](https://www.tradingview.com/pine-script-reference/v6/#const_text.format_italic), or [text.format_none](https://www.tradingview.com/pine-script-reference/v6/#const_text.format_none) (no special formatting; default value). It also accepts text.format_bold + text.format_italic to display text that is both bold and italicized.

## Text formatting (cont. 1)

The size parameter in [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) and the text_size parameter in [box.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.new) and [table.cell()](https://www.tradingview.com/pine-script-reference/v6/#fun_table.cell) specify the size of the text displayed in the drawn objects. The parameters accept both “string” size.* constants and “int” typographic sizes. A “string” size.* constant represents one of six fixed sizing options. An “int” size value can be any positive integer, allowing scripts to replicate the size.* values or use other customized sizing.

This table lists the size.* constants and their equivalent “int” sizes for [tables](https://www.tradingview.com/pine-script-docs/concepts/tables/), [boxes](https://www.tradingview.com/pine-script-docs/concepts/lines-and-boxes/#boxes), and [labels](https://www.tradingview.com/pine-script-docs/concepts/text-and-shapes/#labels):

|  “string” constant |  “int” text_size in tables and boxes |  “int” size in labels |
|  size.auto |  0 |  0 |
|  size.tiny |  8 |  ~7 |
|  size.small |  10 |  ~10 |
|  size.normal |  14 |  12 |
|  size.large |  20 |  18 |
|  size.huge |  36 |  24 |
