---
title: "Text and shapes: Creating and modifying labels"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Text and shapes: Creating and modifying labels."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-8.md
---

# Text and shapes

> Source: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Text and shapes: Creating and modifying labels.

## Creating and modifying labels

The [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) function creates a new label object on the chart. It has the following signatures:

```

label.new(point, text, xloc, yloc, color, style, textcolor, size, textalign, tooltip, text_font_family, force_overlay, text_formatting) → series label

label.new(x, y, text, xloc, yloc, color, style, textcolor, size, textalign, tooltip, text_font_family, force_overlay, text_formatting) → series label
```

The difference between the two signatures is how they specify the label’s coordinates on the chart. The first signature uses a point parameter, which accepts a [chart point](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) object. The second signature uses x and y parameters, which accept “series int/float” values. For both signatures, the x-coordinate of a label can be either a bar index or time value, depending on the xloc property.

## Creating and modifying labels (cont. 1)

The setter functions allowing you to change a label's properties are:
- [label.set_x()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_x)
- [label.set_y()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_y)
- [label.set_xy()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_xy)
- [label.set_point()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_point)
- [label.set_text()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_text)
- [label.set_xloc()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_xloc)
- [label.set_yloc()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_yloc)
- [label.set_color()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_color)
- [label.set_style()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_style)
- [label.set_textcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_textcolor)
- [label.set_size()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_size)
- [label.set_textalign()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_textalign)
- [label.set_tooltip()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_tooltip)
- [label.set_text_font_family()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_text_font_family)
- [label.set_text_formatting()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_text_formatting)

They all have a similar signature. The one for [label.set_color()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_color) is:

```

label.set_color(id, color) → void
```
