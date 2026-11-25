---
title: "To Pine Script® version 5: Changed the default session days for ​time()​ and ​time_close()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-5
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 5: Changed the default session days for ​time()​ and ​time_close()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5-6.md
---

# To Pine Script® version 5

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-5 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 5: Changed the default session days for ​time()​ and ​time_close()​.

## Changed the default session days for ​time()​ and ​time_close()​

The default set of days for session strings used in the [time()](https://www.tradingview.com/pine-script-reference/v5/#fun_time) and [time_close()](https://www.tradingview.com/pine-script-reference/v5/#fun_time_close) functions, and returned by [input.session()](https://www.tradingview.com/pine-script-reference/v5/#fun_input%7Bdot%7Dsession), has changed from "23456" (Monday to Friday) to "1234567" (Sunday to Saturday):

```
// On symbols that are traded during weekends, this will behave differently in v4 and v5.
t0 = time("1D", "1000-1200")
// v5 equivalent of the behavior of `t0` in v4.
t1 = time("1D", "1000-1200:23456")
// v5 equivalent of the behavior of `t0` in v5.
t2 = time("1D", "1000-1200:1234567")
```

This change in behavior should not have much impact on scripts running on conventional markets that are closed during weekends. If it is important for you to ensure your session definitions preserve their v4 behavior in v5 code, add ":23456" to your session strings. See this manual’s page on [Sessions](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) for more information.

## ​strategy.exit()​ now must do something

Gone are the days when the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy%7Bdot%7Dexit) function was allowed to loiter. Now it must actually have an effect on the strategy by using at least one of the following parameters: profit, limit, loss, stop, or one of the following pairs: trail_offset combined with either trail_price or trail_points. When uses of [strategy.exit()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy%7Bdot%7Dexit) not meeting these criteria trigger an error while converting a strategy to v5, you can safely eliminate these lines, as they didn’t do anything in your code anyway.

## Invalid argument ‘style’/‘linestyle’ in ‘plot’/‘hline’ call

To make this work, you need to change the “int” arguments used for the style and linestyle arguments in [plot()](https://www.tradingview.com/pine-script-reference/v5/#fun_plot) and [hline()](https://www.tradingview.com/pine-script-reference/v5/#fun_hline) for built-in constants:

```
// Will cause an error during conversion
plotStyle = input(1)
hlineStyle = input(1)
plot(close, style = plotStyle)
hline(100, linestyle = hlineStyle)

// Will work in v5
//@version=5
indicator("")
plotStyleInput = input.string("Line", options = ["Line", "Stepline", "Histogram", "Cross", "Area", "Columns", "Circles"])
hlineStyleInput = input.string("Solid", options = ["Solid", "Dashed", "Dotted"])

plotStyle = plotStyleInput == "Line" ? plot.style_line :
      plotStyleInput == "Stepline" ? plot.style_stepline :
      plotStyleInput == "Histogram" ? plot.style_histogram :
      plotStyleInput == "Cross" ? plot.style_cross :
      plotStyleInput == "Area" ? plot.style_area :
      plotStyleInput == "Columns" ? plot.style_columns :
      plot.style_circles

hlineStyle = hlineStyleInput == "Solid" ? hline.style_solid :
      hlineStyleInput == "Dashed" ? hline.style_dashed :
      hline.style_dotted

plot(close, style = plotStyle)
hline(100, linestyle = hlineStyle)
```

See the [Some function parameters now require built-in arguments](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5.md) section of this guide for more information.

## Undeclared identifier ‘input.%input_name%’

To fix this issue, remove the input.* constants from your code:

```
// Will cause an error during conversion
_integer = input.integer
_bool = input.bool
i1 = input(1, "Integer", _integer)
i2 = input(true, "Boolean", _bool)

// Will work in v5
i1 = input.int(1, "Integer")
i2 = input.bool(true, "Boolean")
```

See the User Manual’s page on [Inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md), and the [Some function parameters now require built-in arguments](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5.md) section of this guide for more information.
