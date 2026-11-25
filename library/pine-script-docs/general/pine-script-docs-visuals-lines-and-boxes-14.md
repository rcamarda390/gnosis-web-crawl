---
title: "Lines and boxes: Creating boxes (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Creating boxes (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-15.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Creating boxes (cont. 2).

## Creating boxes (cont. 2)

When the specified x-coordinates represent bar index values, it's important to note that the minimum x-coordinate allowed is bar_index - 10000. For larger offsets, one can use [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_time).

bgcolor

Specifies the background color of the space inside the box. The default value is [color.blue](https://www.tradingview.com/pine-script-reference/v6/#var_color.blue).

text

The text to display inside the box. By default, its value is an empty string.

text_size

Specifies the size of the text within the box. It accepts both “int” size values and “string” size.* constants. The “int” size can be any positive integer. The size.* constants and their equivalent “int” sizes are: [size.auto](https://www.tradingview.com/pine-script-reference/v6/#var_size.auto) (0), [size.tiny](https://www.tradingview.com/pine-script-reference/v6/#var_size.tiny) (8), [size.small](https://www.tradingview.com/pine-script-reference/v6/#var_size.small) (10), [size.normal](https://www.tradingview.com/pine-script-reference/v6/#var_size.normal) (14), [size.large](https://www.tradingview.com/pine-script-reference/v6/#var_size.large) (20), and [size.huge](https://www.tradingview.com/pine-script-reference/v6/#var_size.huge) (36). The default value is [size.auto](https://www.tradingview.com/pine-script-reference/v6/#var_size.auto).

text_color

Controls the color of the text. Its default is [color.black](https://www.tradingview.com/pine-script-reference/v6/#var_color.black).

text_halign

Specifies the horizontal alignment of the text within the box's boundaries. It accepts one of the following: [text.align_left](https://www.tradingview.com/pine-script-reference/v6/#var_text.align_left), [text.align_right](https://www.tradingview.com/pine-script-reference/v6/#var_text.align_right), or [text.align_center](https://www.tradingview.com/pine-script-reference/v6/#var_text.align_center) (default).

text_valign

## Creating boxes (cont. 3)

Specifies the vertical alignment of the text within the box's boundaries. It accepts one of the following: [text.align_top](https://www.tradingview.com/pine-script-reference/v6/#var_text.align_top), [text.align_bottom](https://www.tradingview.com/pine-script-reference/v6/#var_text.align_bottom), or [text.align_center](https://www.tradingview.com/pine-script-reference/v6/#var_text.align_center) (default).

text_wrap

Determines whether the box will wrap the text within it. If its value is [text.wrap_auto](https://www.tradingview.com/pine-script-reference/v6/#var_text.wrap_auto), the box wraps the text to ensure it does not span past its vertical borders. It also clips the wrapped text when it extends past the bottom. If the value is [text.wrap_none](https://www.tradingview.com/pine-script-reference/v6/#var_text.wrap_none), the box displays the text on a single line that can extend beyond its borders. The default is [text.wrap_none](https://www.tradingview.com/pine-script-reference/v6/#var_text.wrap_none).

text_font_family

Defines the font family of the box's text. Using [font.family_default](https://www.tradingview.com/pine-script-reference/v6/#var_font.family_default) displays the box's text with the system's default font. The [font.family_monospace](https://www.tradingview.com/pine-script-reference/v6/#var_font.family_monospace) displays the text in a monospace format. The default value is [font.family_default](https://www.tradingview.com/pine-script-reference/v6/#var_font.family_default).

force_overlay

If true, the drawing will display on the main chart pane, even when the script occupies a separate pane. Optional. The default is false.

text_formatting
