---
title: "Inputs: Price input (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/inputs
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Inputs: Price input (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-15.md
---

# Inputs

> Source: https://www.tradingview.com/pine-script-docs/concepts/inputs · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Inputs: Price input (cont. 2).

## Price input (cont. 2)

Note that:
- Setting input times and prices together is possible only if there is exactly one input pair per inline value. If the inputs do not include inline arguments, or if more inputs have the same argument, the script sets times and prices separately.
- The script creates the drawing by constructing an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) of [chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), then using that array in a [polyline.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.new) call. Refer to the [Polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) section of the [Lines and boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) page to learn more about polyline drawings.

## Enum input

The [input.enum()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.enum) function creates a dropdown input that displays field titles corresponding to distinct members (possible values) of an [enum type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). The function returns one of the unique, named values from a declared [enum](by-subject/pine-script-docs/general/pine-script-docs-language-enums.md), which scripts can use in calculations and logic requiring more strict control over allowed values and operations. Supply a list of enum members to the options parameter to specify the members users can select from the dropdown. If one does not specify an enum field's title, its title is the “string” representation of its name.

This example declares a SignalType enum with four fields representing named signal display modes: long, short, both, and none. The script uses a member of this [enum type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) as the defval argument in the [input.enum()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.enum) call to generate a dropdown in the “Inputs” tab, allowing users to select one of the enum's titles to control which signals it displays on the chart:

## Enum input (cont. 1)

```
//@version=6
indicator("Enum input demo", overlay = true)

//@enum         An enumeration of named values representing signal display modes.
//@field long   Named value to specify that only long signals are allowed.
//@field short  Named value to specify that only short signals are allowed.
//@field both   Named value to specify that either signal type is allowed.
//@field none   Named value to specify that no signals are allowed.
enum SignalType
    long  = "Only long signals"
    short = "Only short signals"
    both  = "Long and short signals"
    none

//@variable An enumerator (member) of the `SignalType` enum. Controls the script's signals.
SignalType sigInput = input.enum(SignalType.long, "Signal type")

// Calculate moving averages.
float ma1 = ta.sma(ohlc4, 10)
float ma2 = ta.sma(ohlc4, 200)
// Calculate cross signals.
bool longCross  = ta.crossover(close, math.max(ma1, ma2))
bool shortCross = ta.crossunder(close, math.min(ma1, ma2))
// Calculate long and short signals based on the selected `sigInput` value.
bool longSignal = (sigInput == SignalType.long or sigInput == SignalType.both) and longCross
bool shortSignal = (sigInput == SignalType.short or sigInput == SignalType.both) and shortCross

// Plot shapes for the `longSignal` and `shortSignal`.
plotshape(longSignal, "Long signal", shape.triangleup, location.belowbar, color.teal, size = size.normal)
plotshape(shortSignal, "Short signal", shape.triangledown, location.abovebar, color.maroon, size = size.normal)
// Plot the moving averages.
plot(ma1, "Fast MA")
plot(ma2, "Slow MA")
```

Note that:
- The sigInput value is the SignalType member whose field contains the selected title.
- Since we did not specify a title for the none field of the enum, its title is the “string” representation of its name (“none”), as we see in the above image of the enum input's dropdown.
