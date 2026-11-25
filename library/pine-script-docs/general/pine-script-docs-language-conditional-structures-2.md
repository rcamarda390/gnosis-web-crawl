---
title: "Conditional structures: ​if​ used for its side effects"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/conditional-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Conditional structures: ​if​ used for its side effects."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures-3.md
---

# Conditional structures

> Source: https://www.tradingview.com/pine-script-docs/language/conditional-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Conditional structures: ​if​ used for its side effects.

## ​if​ used for its side effects

An [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure used for its side effects has the following syntax:

```

if <expression>

    <local_block>

{else if <expression>

    <local_block>}

[else

    <local_block>]
```

where:
- Parts enclosed in square brackets ([]) can appear zero or one time, and those enclosed in curly braces ({}) can appear zero or more times.
- <expression> must be of “bool” type or be auto-castable to that type, which is only possible for “int” or “float” values (see the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page).
- <local_block> consists of zero or more statements followed by a return value, which can be a tuple of values. It must be indented by four spaces or a tab.
- There can be zero or more else if clauses.
- There can be zero or one else clause.

When the <expression> following the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) evaluates to [true](https://www.tradingview.com/pine-script-reference/v6/#const_true), the first local block is executed, the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure's execution ends, and the value(s) evaluated at the end of the local block are returned.

When the <expression> following the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) evaluates to [false](https://www.tradingview.com/pine-script-reference/v6/#const_false), the successive else if clauses are evaluated, if there are any. When the <expression> of one evaluates to [true](https://www.tradingview.com/pine-script-reference/v6/#const_true), its local block is executed, the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure's execution ends, and the value(s) evaluated at the end of the local block are returned.

## ​if​ used for its side effects (cont. 1)

When no <expression> has evaluated to [true](https://www.tradingview.com/pine-script-reference/v6/#const_true) and an else clause exists, its local block is executed, the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure's execution ends, and the value(s) evaluated at the end of the local block are returned.

When no <expression> has evaluated to [true](https://www.tradingview.com/pine-script-reference/v6/#const_true) and no else clause exists, [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) is returned. The only exception to this is if the structure returns “bool” values – in that case, [false](https://www.tradingview.com/pine-script-reference/v6/#const_false) is returned instead.

Using [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structures for their side effects can be useful to manage the order flow in strategies, for example. While the same functionality can often be achieved using the when parameter in strategy.*() calls, code using [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structures is easier to read:

```
if (ta.crossover(source, lower))
    strategy.entry("BBandLE", strategy.long, stop=lower,
                   oca_name="BollingerBands",
                   oca_type=strategy.oca.cancel, comment="BBandLE")
else
    strategy.cancel(id="BBandLE")
```

Restricting the execution of your code to specific bars can be done using [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structures, as we do here to restrict updates to our label to the chart's last bar:

```
//@version=6
indicator("", "", true)
var ourLabel = label.new(bar_index, na, na, color = color(na), textcolor = color.orange)
if barstate.islast
    label.set_xy(ourLabel, bar_index + 2, hl2[1])
    label.set_text(ourLabel, str.tostring(bar_index + 1, "# bars in chart"))
```
