---
title: "Release notes: August 2022"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: August 2022."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-26.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-28.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: August 2022.

## August 2022

A new label style [label.style_text_outline](https://www.tradingview.com/pine-script-reference/v5/#const_label.style_text_outline) was added.

A new parameter for the [ta.pivot_point_levels()](https://www.tradingview.com/pine-script-reference/v5/#fun_ta.pivot_point_levels) function was added:
- developing - If false, the values are those calculated the last time the anchor condition was true. They remain constant until the anchor condition becomes true again. If true, the pivots are developing, i.e., they constantly recalculate on the data developing between the point of the last anchor (or bar zero if the anchor condition was never true) and the current bar. Cannot be true when type is set to "Woodie".

A new parameter for the [box.new()](https://www.tradingview.com/pine-script-reference/v5/#fun_box.new) function was added:
- text_wrap - It defines whether the text is presented in a single line, extending past the width of the box if necessary, or wrapped so every line is no wider than the box itself.

This parameter supports two arguments:
- [text.wrap_none](https://www.tradingview.com/pine-script-reference/v5/#const_text.wrap_none) - Disabled wrapping mode for [box.new](https://www.tradingview.com/pine-script-reference/v5/#fun_box.new) and [box.set_text_wrap](https://www.tradingview.com/pine-script-reference/v5/#fun_box.set_text_wrap) functions.
- [text.wrap_auto](https://www.tradingview.com/pine-script-reference/v5/#const_text.wrap_auto) - Automatic wrapping mode for [box.new](https://www.tradingview.com/pine-script-reference/v5/#fun_box.new) and [box.set_text_wrap](https://www.tradingview.com/pine-script-reference/v5/#fun_box.set_text_wrap) functions.

## August 2022 (cont. 1)

New built-in functions were added:
- [ta.min()](https://www.tradingview.com/pine-script-reference/v5/#fun_ta.min) - Returns the all-time low value of source from the beginning of the chart up to the current bar.
- [ta.max()](https://www.tradingview.com/pine-script-reference/v5/#fun_ta.max) - Returns the all-time high value of source from the beginning of the chart up to the current bar.

A new annotation //@strategy_alert_message was added. If the annotation is added to the strategy, the text written after it will be automatically set as the default alert message in the [Create Alert] window.

```
//@version=5
// @strategy_alert_message My Default Alert Message
strategy("My Strategy")
plot(close)
```

## July 2022

It is now possible to fine-tune where a script's plot values are displayed through the introduction of new arguments for the display parameter of the [plot()](https://www.tradingview.com/pine-script-reference/v5/#fun_plot), [plotchar()](https://www.tradingview.com/pine-script-reference/v5/#fun_plotchar), [plotshape()](https://www.tradingview.com/pine-script-reference/v5/#fun_plotshape), [plotarrow()](https://www.tradingview.com/pine-script-reference/v5/#fun_plotarrow), [plotcandle()](https://www.tradingview.com/pine-script-reference/v5/#fun_plotcandle), and [plotbar()](https://www.tradingview.com/pine-script-reference/v5/#fun_plotbar) functions.
