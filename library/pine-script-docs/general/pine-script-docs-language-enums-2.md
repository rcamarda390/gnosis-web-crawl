---
title: "Enums: Declaring an enum (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/enums
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Enums: Declaring an enum (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-enums.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-enums-3.md
---

# Enums

> Source: https://www.tradingview.com/pine-script-docs/language/enums · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Enums: Declaring an enum (cont. 1).

## Declaring an enum (cont. 1)

For example, this code block declares a Signal enum with three fields: buy, sell, and neutral. Each field represents a distinct member (possible value) of the Signal [enum type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). Any variable declared with this type accepts only these members or [na](https://www.tradingview.com/pine-script-reference/v6/#var_na):

```
//@enum           An enumeration of named values representing buy, sell, and neutral signal states.
//@field buy      Represents a "Buy signal" state.
//@field sell     Represents a "Sell signal" state.
//@field neutral  Represents a "neutral" state.
enum Signal
    buy     = "Buy signal"
    sell    = "Sell signal"
    neutral
```

Note that:
- The Signal identifier represents the enum’s name, which signifies the unique type to which the fields belong.
- We use the //@enum and //@field [annotations](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) to document the meaning of the enum and its members in the code.
- Unlike the buy and sell fields, the neutral field does not include a specified title. Therefore, its title is the “string” representation of its name ("neutral").

To retrieve a member of an enum, use dot notation syntax on the enum name. For example, the following expression retrieves the fieldName member of the enumName type:

```
enumName.fieldName
```

As with other types, scripts can assign enum members to variables, function parameters, and [UDT](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) fields, enabling strict control over their allowed values.

For instance, the code line below declares a mySignal variable whose value is the neutral member of the Signal enum. Any value assigned to this variable later must also be of the same [enum type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md):

```
mySignal = Signal.neutral
```

## Declaring an enum (cont. 2)

Note that the above line does not require specifying the variable’s type as Signal, because the compiler can automatically determine that information from the assigned value. However, if we use [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) as the initial value instead, we must include Signal as the variable’s type keyword to specify that mySignal accepts members of the Signal type:

```
Signal mySignal = na
```

## Using enums

Scripts can compare enum members with the [==](https://www.tradingview.com/pine-script-reference/v6/#op_==) and [!=](https://www.tradingview.com/pine-script-reference/v6/#op_!=) operators and use the results of those comparisons in [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), allowing the convenient creation of logical patterns with a reduced risk of unintended values or operations.

The following example declares an OscType enum with three fields representing different oscillator choices: rsi, mfi, and cci. The calcOscillator() function compares the OscType members within a [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structure to determine which ta.*() function it uses to calculate an oscillator. The script calls calcOscillator() using the value from an [enum input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) as the selection argument, and then plots the returned oscillator value on the chart:
