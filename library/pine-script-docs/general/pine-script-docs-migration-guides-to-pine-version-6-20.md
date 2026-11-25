---
title: "To Pine Script® version 6: The ​transp​ parameter is removed"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: The ​transp​ parameter is removed."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-19.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-21.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: The ​transp​ parameter is removed.

## The ​transp​ parameter is removed

In Pine v4 and earlier, [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) and similar functions had a transp parameter that specified the transparency of the resulting plot.

Pine v5 deprecated and hid the transp parameter, because it is not fully compatible with the color system that Pine currently uses. Using both transparency settings together can result in unexpected behavior, as the transp parameter can get overwritten by the transparency of the color passed to the function. In v5, using the [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new) function and not the transp parameter avoids any such conflicts.

Pine v6 removes the transp parameter completely from the following functions: [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor), [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill), [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot), [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow), [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar), and [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape). Whenever the [converter](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md) encounters a transp argument, it removes the argument from the converted v6 script.

Fix: To set the transparency of a drawn plot, use the [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new) function. Pass the color value as the first argument, and the desired transparency value as the second.

For example, this v5 code uses the hidden transp parameter to set the color of the plot to 80 transparency:

```
//@version=5
indicator("Transparency demo v5")

color myColor = close > open ? color.green : color.red
plot(close, color = myColor, transp = 80)
```

## The ​transp​ parameter is removed (cont. 1)

In Pine v6, the same result can be achieved using [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new):

```
//@version=6
indicator("Transparency demo v6")

color myColor = close > open ? color.green : color.red
plot(close, color = color.new(myColor, 80))
```

If you need to preserve the color inputs in the “Settings/Style” menu, you must ensure that every color that gets passed to every [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new) call is qualified as either “const” or “input”. If at least one of these [color](https://www.tradingview.com/pine-script-reference/v6/#type_color) values is calculated dynamically (like the code above), the color selector does not appear in the settings:

You can learn more about why this happens and how to avoid it [here](by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md).
