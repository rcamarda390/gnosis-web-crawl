---
title: "Type system: Value types (cont. 12)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Value types (cont. 12)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-16.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-18.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Value types (cont. 12).

## Value types (cont. 12)

```
//@version=6
indicator("Enum types demo", overlay = true)

//@enum       An enumeration of named values for moving average selection.
//@field sma  Specifies a Simple Moving Average.
//@field ema  Specifies an Exponential Moving Average.
//@field wma  Specifies a Weighted Moving Average.
//@field hma  Specifies a Hull Moving Average.
enum maChoice
    sma = "Simple Moving Average"
    ema = "Exponential Moving Average"
    wma = "Weighted Moving Average"
    hma = "Hull Moving Average"

//@variable The `maChoice` member representing a selected moving average name.
//          This variable's type is "input maChoice".
maChoice maInput = input.enum(maChoice.sma, "Moving average type")
//@variable The length of the moving average.
int lengthInput = input.int(20, "Length", 1, 4999)

//@variable The moving average corresponding to the selected enum member.
float selectedMA = switch maInput
    maChoice.sma => ta.sma(close, lengthInput)
    maChoice.ema => ta.ema(close, lengthInput)
    maChoice.wma => ta.wma(close, lengthInput)
    maChoice.hma => ta.hma(close, lengthInput)

// Plot the `selectedMA` value.
plot(selectedMA, "Selected moving average", color.teal, 3)
```

See the [Enums](by-subject/pine-script-docs/general/pine-script-docs-language-enums.md) page and the [Enum input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) section of the [Inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) page to learn more about using enums and enum inputs.

## Reference types

All the types covered in the following sections are reference types. These types do not directly represent values. Instead, scripts use them to create objects: logical entities that store data in a distinct location. Variables of reference types hold references, also known as IDs, that identify objects in memory and enable access to their data.

In contrast to [value types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), which support any [type qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), instances of a reference type automatically inherit the “series” qualifier, because each instance is unique. Additionally, because reference types do not represent values, they are not compatible with any arithmetic or logical [operators](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md).

For advanced information about how these types differ from value types, see the [Value vs. reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section at the bottom of the page.

#### plot and hline

Pine Script uses the “plot” and “hline” types to display [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) and horizontal [levels](by-subject/pine-script-docs/general/pine-script-docs-visuals-levels.md) on the chart. The [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) and [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) functions create instances of these types. Each call to these functions returns a reference (ID) to a specific “plot” or “hline” instance. Scripts can assign the references returned by these functions to variables for use with the [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) function, which colors the space between two displayed plots or levels.
