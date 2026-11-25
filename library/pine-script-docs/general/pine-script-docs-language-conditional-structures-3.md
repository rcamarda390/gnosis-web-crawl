---
title: "Conditional structures: ​if​ used for its side effects (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/conditional-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Conditional structures: ​if​ used for its side effects (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures-4.md
---

# Conditional structures

> Source: https://www.tradingview.com/pine-script-docs/language/conditional-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Conditional structures: ​if​ used for its side effects (cont. 2).

## ​if​ used for its side effects (cont. 2)

Note that:
- We initialize the ourLabel variable on the script's first bar only, as we use the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) declaration mode. The value used to initialize the variable is provided by the [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label%7Bdot%7Dnew) function call, which returns a label ID pointing to the label it creates. We use that call to set the label's properties because once set, they will persist until we change them.
- What happens next is that on each successive bar the Pine Script runtime will skip the initialization of ourLabel, and the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure's condition ([barstate.islast](https://www.tradingview.com/pine-script-reference/v6/#var_barstate%7Bdot%7Dislast)) is evaluated. It returns false on all bars until the last one, so the script does nothing on most historical bars after bar zero.
- On the last bar, [barstate.islast](https://www.tradingview.com/pine-script-reference/v6/#var_barstate%7Bdot%7Dislast) becomes true and the structure's local block executes, modifying on each chart update the properties of our label, which displays the number of bars in the dataset.
- We want to display the label's text without a background, so we make the label's background [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) in the [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label%7Bdot%7Dnew) function call, and we use hl2[1] for the label's y position because we don't want it to move all the time. By using the average of the previous bar's [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) and [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) values, the label doesn't move until the moment when the next realtime bar opens.

## ​if​ used for its side effects (cont. 3)

- We use bar_index + 2 in our [label.set_xy()](https://www.tradingview.com/pine-script-reference/v6/#fun_label%7Bdot%7Dset_xy) call to offset the label to the right by two bars.

## ​if​ used to return a value

An [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure used to return one or more values has the following syntax:

```

[<declaration_mode>] [<type>] <identifier> = if <expression>

    <local_block>

{else if <expression>

    <local_block>}

[else

    <local_block>]
```

where:
- Parts enclosed in square brackets ([]) can appear zero or one time, and those enclosed in curly braces ({}) can appear zero or more times.
- <declaration_mode> is the variable's [declaration mode](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md)
- <type> is optional, as in almost all Pine Script variable declarations (see [types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md))
- <identifier> is the variable's [name](by-subject/pine-script-docs/general/pine-script-docs-language-identifiers.md)
- <expression> can be a literal, a variable, an expression or a function call.
- <local_block> consists of zero or more statements followed by a return value, which can be a tuple of values. It must be indented by four spaces or a tab.
- The value assigned to the variable is the return value of the <local_block>, or [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) if no local block is executed. If other local blocks return “bool” values, [false](https://www.tradingview.com/pine-script-reference/v6/#const_false) will be returned instead.

This is an example:

```
//@version=6
indicator("", "", true)
string barState = if barstate.islastconfirmedhistory
    "islastconfirmedhistory"
else if barstate.isnew
    "isnew"
else if barstate.isrealtime
    "isrealtime"
else
    "other"

f_print(_text) =>
    var table _t = table.new(position.middle_right, 1, 1)
    table.cell(_t, 0, 0, _text, bgcolor = color.yellow)
f_print(barState)
```

It is possible to omit the else block. In this case, if the condition is false, an empty value (na, false, or "") will be assigned to the var_declarationX variable.
