---
title: "Colors: Maintaining automatic color selectors (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/colors
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Colors: Maintaining automatic color selectors (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-colors-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-colors-10.md
---

# Colors

> Source: https://www.tradingview.com/pine-script-docs/visuals/colors · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Colors: Maintaining automatic color selectors (cont. 2).

## Maintaining automatic color selectors (cont. 2)

In practice, the creation of [“simple”](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or [“series”](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) colors is also most often due to using [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new) and [color.rgb()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.rgb) functions. The qualifier of the color that these functions return is the strongest qualifier of the values passed to them. If each call to these functions passes only “const” values, the resulting colors are also “const”, and the script does display them in the “Style” menu.

NoticeThe [color.from_gradient()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.from_gradient) function always returns a “series color” value, regardless of the parameters passed to it. If it’s used in a script, all of the script’s colors are calculated at runtime.

For example, let’s try to make the plots in the script above semi-transparent by adding a transparency of 50 to its colors via [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new). The easiest way to do this is to wrap the plotColor variable with [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new), like in the example below:

```
//@version=6
indicator("Color picker showcase")
plotColor = color.new(close > open ? color.teal : color.red, 50)
plot(close, color = plotColor)
```

Unfortunately, with these changes the “Style” tab does not display a color picker any longer. This is because we use the “series bool” condition close > open to decide the color, and then pass the result of this expression to a single [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new) call. The qualified type of the calculated color that it returns is “series color”.

## Maintaining automatic color selectors (cont. 3)

To avoid this, we can ensure that every calculated color created by [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new) is a “const color”. Below, we wrap [color.teal](https://www.tradingview.com/pine-script-reference/v6/#const_color.teal) and [color.red](https://www.tradingview.com/pine-script-reference/v6/#const_color.red) separately with [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new) — creating two constant calculated colors in the process — and then decide which one to assign to plotColor based on the condition. And while the plotColor variable is a “series color”, each [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new) call returns a constant color, so the script displays a color picker in the “Style” tab:

```
//@version=6
indicator("Color picker showcase")
plotColor = close > open ? color.new(color.teal, 50) : color.new(color.red, 50)
plot(close, color = plotColor)
```

To calculate the colors at runtime, create custom color inputs for all of the colors that are to be editable. This approach requires more effort, but allows significantly more control over what the user can affect. Learn more about creating color inputs on the [Inputs page](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md).
