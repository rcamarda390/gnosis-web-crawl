---
title: "To Pine Script® version 6: Mutable variables are always “series”"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: Mutable variables are always “series”."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-10.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: Mutable variables are always “series”.

## Mutable variables are always “series”

In Pine v5, some mutable variables are qualified as “series” values but are erroneously qualified as “const”. This behavior is incorrect and allows a programmer to pass them where “series” variables are usually not accepted.

For example, the [ta.ema()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.ema) function expects its length argument to be an integer qualified as “simple” or weaker (see the [Qualifiers hierarchy](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md)). In the example script below the seriesLen variable is effectively a “series” type because its value changes between bars. In v5, seriesLen can be passed to [ta.ema()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.ema). Although this does not raise an error, it does not work as expected, because only its first recorded value 1 is used as the length in the script:

```
//@version=5
indicator("`const` mutable variables demo")

// Variable is effectively of `series int` type.
var seriesLen = 0
seriesLen += 1

// `ta.ema()` only uses `length = 1` throughout execution, even as `seriesLen` changes.
plot(ta.ema(close, seriesLen))
```

In v6, seriesLen is correctly parsed as a “series int” type, and raises a compilation error if passed in place of the expected “simple int” argument for length.

Fix: Pass values of the expected qualified type to built-in functions. In our example, set the length argument to a “const int” value.

```
//@version=6
indicator("`const` mutable variables demo")

// Variable is now of `const int` type.
var seriesLen = 1

// `ta.ema()` uses `length = 1` throughout execution.
plot(ta.ema(close, seriesLen))
```

## Color changes

The color values behind some of the color.* constants have changed in Pine v6 to better reflect the TradingView palette:

|  Constant name |  Pine v5 color |  Pine v6 color |
|  color.red |  #FF5252 |  #F23645 |
|  color.teal |  #00897B |  #089981 |
|  color.yellow |  #FFEB3B |  #FDD835 |

Additionally, the default text color for [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) is now color.white in v6 (previously color.black in v5) to ensure that the text is more visible against the default color.blue label.

```
//@version=6
indicator("Default colors v6")

color defaultColor = switch
    bar_index == last_bar_index     => color.yellow
    bar_index == last_bar_index - 1 => color.green
    bar_index == last_bar_index - 2 => color.red
    => na
bgcolor(defaultColor)

if barstate.islastconfirmedhistory
    label.new(bar_index + 2, 0, "Default text color")
```
