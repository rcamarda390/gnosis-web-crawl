---
title: "Libraries: Enum types"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/libraries
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Libraries: Enum types."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries-7.md
---

# Libraries

> Source: https://www.tradingview.com/pine-script-docs/concepts/libraries · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Libraries: Enum types.

## Enum types

Libraries can also export [enum types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), allowing other scripts to import sets of predefined, named constants that help control the values accepted by variables, conditional expressions, and [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

For example, this library exports a State enum with three fields representing distinct signal states: long, short, and neutral. These fields represent the possible values a variable, expression, or collection of the [enum type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) can take on:

```
//@version=6
library("Signal")

//@enum           An enumeration of named signal states.
//@field long     Represents a "Long" signal.
//@field short    Represents a "Short" signal.
//@field neutral  Represents a "Neutral" signal.
export enum State
    long    = "Long"
    short   = "Short"
    neutral = "Neutral"
```

A script that imports this library can use the members (values) of the State enum as named states in its logic. Here, we show a simple, hypothetical script that imports the “Signal” library published by the userName user and uses the Signal.State enum to assign one of three possible values to a mySignal variable:

```
//@version=6
indicator("")

import userName/Signal/1 as Signal

// Calculate the median and quarter range values.
float medianValue = ta.median(close, 100)
float rangeValue  = ta.range(close, 100) * 0.25
// Calculate upper and lower channel values.
float upper = medianValue + rangeValue
float lower = medianValue - rangeValue

//@variable Returns `Signal.State.long`, `Signal.State.short`, or `Signal.State.neutral` based on the price action.
Signal.State mySignal = switch
    close > upper => Signal.State.long
    close < lower => Signal.State.short
    =>               Signal.State.neutral

plot(close, color = mySignal == Signal.State.long ? color.green : mySignal == Signal.State.short ? color.red : na)
```

## Enum types (cont. 1)

Similar to exporting [UDTs](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md), a library must export an enum when its exported functions or methods accept or return the [enum’s](by-subject/pine-script-docs/general/pine-script-docs-language-enums.md) members, or when the fields of an exported [UDT](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) accept values of that [enum type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).
